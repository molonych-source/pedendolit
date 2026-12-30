"""
Which articles have a PubMed Central copy that is NOT free to read yet?

A PMC number does not mean the article is open: publishers can hold the PMC copy back,
usually for 12 months. The page must not label those "Free full text". This script asks
PubMed for the release date of every article with a PMC number and writes
pmc_embargo.json, which build_dashboard.py reads:

  checked_through  the store's last_run_date when this ran
  embargo          {pmid: "YYYY-MM-DD"} for copies released in the future

Safe to skip: a recent subscription article that has not been checked simply shows no
free link until this runs again. Holds end by themselves on their date.

Usage: python3 pmc_embargo.py     (about half a minute, before build_dashboard.py)
"""
import json, os, re, time, datetime, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"


def summaries(ids):
    data = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(ids), "retmode": "json",
                                   "tool": "pedendolit"}).encode()
    for attempt in range(4):
        try:
            with urllib.request.urlopen(URL, data, timeout=30) as r:
                return json.load(r)["result"]
        except Exception as e:
            err = e
            time.sleep(2 * (attempt + 1))
    raise SystemExit(f"PubMed did not answer, nothing written: {err}")


def main():
    store = json.load(open(os.path.join(HERE, "pedendolit-data.json")))
    ids = [str(a["pmid"]) for a in store["articles"] if a.get("pmc_url")]
    today = datetime.date.today().isoformat()
    embargo, seen = {}, 0
    chunks = [ids[i:i + 200] for i in range(0, len(ids), 200)]
    # Each request takes about 2 seconds, so 3 at a time stays under PubMed's 3 per second.
    with ThreadPoolExecutor(3) as pool:
        answers = list(pool.map(summaries, chunks))
    for chunk, res in zip(chunks, answers):
        for p in chunk:
            rec = res.get(p) or {}
            seen += "articleids" in rec
            for x in rec.get("articleids", []):
                m = re.search(r"embargo-date: *(\d{4})/(\d\d)/(\d\d)", x["value"])
                if m and "-".join(m.groups()) > today:
                    embargo[p] = "-".join(m.groups())
    if seen < len(ids) * 0.99:
        raise SystemExit(f"only {seen} of {len(ids)} records came back, nothing written")
    with open(os.path.join(HERE, "pmc_embargo.json"), "w") as f:
        json.dump({"checked_through": store["last_run_date"][:10], "embargo": embargo}, f, indent=0, sort_keys=True)
    print(f"checked {seen} PMC copies: {len(embargo)} not free yet")


if __name__ == "__main__":
    main()
