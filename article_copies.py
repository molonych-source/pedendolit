#!/usr/bin/env python3
"""One paper, one entry: combines the copies of a paper that PubMed lists separately.

Two situations:
  same DOI            two PubMed records of one article. Certain, so combined automatically.
  different journals  a statement co-published in 2-3 journals. Matching on title and authors
                      is sometimes wrong, so these are combined only once approved: listed in
                      article_copies.json "same_paper", or folded as "copy" in
                      guideline_groups.json.

combine() is called by build_dashboard.py and only shapes the page. The datastore keeps every
record untouched, so undoing a match is just removing it from article_copies.json.

Run by itself, this lists possible new co-publications to approve:
    python3 article_copies.py
Put approved sets in "same_paper" and rejected ones in "not_same" (so they are not asked again).
"""
import collections
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
FULL_ABSTRACT = 800      # characters; below this an "abstract" is usually a stub
STUB_ABSTRACT = 400
LABELS = ("study_type", "ev_level", "impact", "impact_rationale", "tags", "sample_n")
REPLY = re.compile(r"comment|letter|repl(?:y|ies)\b|respon[sd]|^re:|correspondence|^analysis of "
                   r"|editorial|erratum|correction|corrigend", re.I)


def load_config():
    try:
        with open(os.path.join(HERE, "article_copies.json"), encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"same_paper": [], "not_same": []}


def words(text):
    return re.sub(r"[^a-z0-9 ]+", " ", (text or "").lower()).split()


def alike(a, b):
    x, y = set(words(a)), set(words(b))
    return len(x & y) / max(1, len(x | y))


def journal(a):
    return a.get("journal_abbr") or a.get("journal")


def is_free(a, today):
    return a.get("access") == "Open" or bool(
        a.get("pmc_url") and (not a.get("pmc_hold") or a["pmc_hold"] <= today))


def families(articles, cfg, fold):
    """Lists of articles that are the same paper."""
    by = {str(a["pmid"]): a for a in articles}
    parent = {}

    def find(p):
        while parent.get(p, p) != p:
            p = parent[p]
        return p

    def join(pmids):
        pmids = [p for p in map(str, pmids) if p in by]
        for p in pmids[1:]:
            parent[find(p)] = find(pmids[0])

    doi = collections.defaultdict(list)
    for a in articles:
        if a.get("doi"):
            doi[a["doi"].lower()].append(a)
    for d, arts in doi.items():
        for other in arts[1:]:
            # A mistyped DOI in PubMed must not merge two different papers.
            if alike(arts[0]["title"], other["title"]) >= 0.6:
                join([arts[0]["pmid"], other["pmid"]])
            else:
                print(f"  NOTE: same DOI {d} but different titles, kept apart: "
                      f"{arts[0]['pmid']}, {other['pmid']}")
    for pmids in cfg["same_paper"]:
        join(pmids)
    for pmid, (root, kind) in fold.items():
        if kind == "copy":
            join([pmid, root])
    out = collections.defaultdict(list)
    for p in by:
        out[find(p)].append(by[p])
    return [v for v in out.values() if len(v) > 1]


def combine(articles, today, fold):
    """Returns (articles with one entry per paper, {copy pmid: leading pmid}).
    The leading entry carries the other records in "copies"."""
    lead_of = {}
    for fam in families(articles, load_config(), fold):
        # Within one DOI the newest record stands for the article.
        groups = collections.defaultdict(list)
        for a in fam:
            groups[(a.get("doi") or str(a["pmid"])).lower()].append(a)
        heads = []
        for recs in groups.values():
            recs.sort(key=lambda a: int(a["pmid"]), reverse=True)
            head = recs[0]
            free = next((r for r in recs if is_free(r, today)), None)
            if free is not None and not is_free(head, today):
                for k in ("pmc", "pmc_url", "pmc_hold", "access"):
                    head.pop(k, None)
                    if k in free:
                        head[k] = free[k]
            first = min(recs, key=lambda a: a.get("pub_date") or "9999")
            if first is not head:
                # List it when it first appeared; cite it with this record's own issue date.
                head["cite_date"] = head.get("pub_date")
                for k in ("pub_date", "pub_date_precision"):
                    head[k] = first.get(k)
            for r in recs[1:]:
                r["same_article"] = 1
            heads.append(head)
        lead = min(heads, key=lambda a: (
            not is_free(a, today), len(a.get("abstract") or "") < FULL_ABSTRACT,
            a.get("pub_date") or "9999", -len(a.get("abstract") or ""), int(a["pmid"])))
        others = [a for a in heads if a is not lead]
        others += [a for a in fam if a is not lead and a.get("same_article")]

        # One set of labels: from the record PubMed describes most specifically, else the oldest.
        def detail(a):
            return sum(t != "Journal Article" and not t.startswith("Research Support")
                       for t in a.get("pub_types") or [])
        src = min(fam, key=lambda a: (-detail(a), int(a["pmid"])))
        lead.update({k: src.get(k) for k in LABELS})
        lead["regions"] = list(dict.fromkeys(r for a in [lead] + others for r in a.get("regions") or []))
        # A paper is only new if none of its copies was here before.
        lead["is_new"] = all(a.get("is_new") for a in fam)
        lead["review_date"] = min(a.get("review_date") or "9999" for a in fam)
        if len(lead.get("abstract") or "") < STUB_ABSTRACT:
            best = max(others, key=lambda a: len(a.get("abstract") or ""))
            if len(best.get("abstract") or "") >= STUB_ABSTRACT:
                lead["abstract_alt"] = {"text": best["abstract"], "from": journal(best)}
                if not (lead.get("clinical_bottom_line") or "").strip():
                    lead["clinical_bottom_line"] = best.get("clinical_bottom_line")
        lead["copies"] = others
        for a in others:
            lead_of[str(a["pmid"])] = str(lead["pmid"])
    return [a for a in articles if str(a["pmid"]) not in lead_of], lead_of


def candidates(articles, cfg, fold):
    """Pairs in different journals that look like one paper and were never decided."""
    known = {frozenset(map(str, s)) for s in cfg["not_same"]}
    fam_of = {}
    for i, fam in enumerate(families(articles, cfg, fold)):
        for a in fam:
            fam_of[a["pmid"]] = i
    arts = [a for a in articles if len(words(a.get("title"))) >= 4 and not REPLY.search(a["title"])]
    df = collections.Counter(w for a in arts for w in set(words(a["title"])))
    index = collections.defaultdict(list)
    for a in arts:
        for w in sorted(set(words(a["title"])), key=lambda w: (df[w], w))[:4]:
            index[w].append(a)

    def names(a):
        return {re.sub(r"[^a-z]", "", str(x).lower().split(" ")[0]) for x in a.get("authors") or []}

    def month(a):
        d = a.get("pub_date") or "0000-01"
        return int(d[:4]) * 12 + int(d[5:7] or 1)

    seen, out = set(), []
    for group in index.values():
        for i, a in enumerate(group):
            for b in group[i + 1:]:
                key = frozenset((str(a["pmid"]), str(b["pmid"])))
                if key in seen or journal(a) == journal(b) or abs(month(a) - month(b)) > 14:
                    continue
                seen.add(key)
                if key in known or (a["pmid"] in fam_of and fam_of[a["pmid"]] == fam_of.get(b["pmid"])):
                    continue
                na, nb = names(a), names(b)
                if (alike(a["title"], b["title"]) >= 0.8
                        and len(na & nb) >= 0.6 * max(1, min(len(na), len(nb)))):
                    out.append((a, b))
    return out


def main():
    with open(os.path.join(HERE, "pedendolit-data.json"), encoding="utf-8") as f:
        arts = json.load(f)["articles"]
    with open(os.path.join(HERE, "guideline_groups.json"), encoding="utf-8") as f:
        fold = json.load(f)["fold"]
    found = candidates(arts, load_config(), fold)
    print(f"possible co-publications to decide: {len(found)}")
    for a, b in found:
        for x in (a, b):
            print(f"  {x['pmid']}  {x.get('pub_date')}  {journal(x)}: {x['title'][:110]}")
        print()


if __name__ == "__main__":
    main()
