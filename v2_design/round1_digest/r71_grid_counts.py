# ROUND1_RESULTS_DIGEST helper: R7.1 grid counts from each pipeline's frozen grid CSVs (bookkeeping, no new
# computation). Per option: rows, rows by grid_type, pass_full, each pass_* column's 0/1/-1 counts, solvability fails,
# rows inside R9.2 margins, and the ORIGINAL grid's nodes (orig_i_gamma >= 0) with their pass_full count.
import csv, collections, hashlib, json, sys
out = sys.argv[1]; files = sys.argv[2:]
res = {}
for path in files:
    h = hashlib.sha256(); n = 0
    gt = collections.Counter(); cols = collections.defaultdict(collections.Counter)
    orig = collections.Counter(); m_any = 0
    with open(path, "rb") as fb:
        for chunk in iter(lambda: fb.read(1 << 24), b""):
            h.update(chunk)
    with open(path, newline="", encoding="utf-8") as f:
        r = csv.reader(f); hdr = next(r); ix = {k: i for i, k in enumerate(hdr)}
        keys = [k for k in hdr if k.startswith("pass_") or k.startswith("margin_")]
        for row in r:
            n += 1; gt[row[ix["grid_type"]]] += 1
            for k in keys:
                cols[k][row[ix[k]]] += 1
            if any(row[ix[k]] == "1" for k in hdr if k.startswith("margin_")):
                m_any += 1
            if row[ix["orig_i_gamma"]] != "-1":
                orig["nodes"] += 1; orig["pass_full"] += int(row[ix["pass_full"]] == "1")
    res[path] = {"sha256": h.hexdigest(), "rows": n, "grid_type": dict(gt), "columns": {k: dict(v) for k, v in cols.items()},
                 "rows_with_any_margin_flag": m_any, "original_grid": dict(orig)}
    print(path, n, dict(gt), "pass_full", dict(cols["pass_full"]), "orig", dict(orig), flush=True)
with open(out, "x", encoding="utf-8", newline="\n") as f:
    json.dump(res, f, indent=1)
