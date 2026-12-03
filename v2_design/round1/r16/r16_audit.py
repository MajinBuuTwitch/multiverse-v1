# R1.6(b) blindness audit runner (Round 1, after both R9.1 freezes). Builds MV2_R16B_SCAN_r5.py "audit" arguments for one
# pipeline from the pre-lock scan inputs (scan_inputs\, the same files the gate scans used), the transcript copy made
# under R1.6(a), the live pipeline folder (idle), and every push and reply in its INBOX and OUTBOX. Only the scanner
# opens the pipeline's files; it writes hits (string, file name, line number) and coverage only.
# Usage: r16_audit.py <primary|rebuild> <transcript copy>
import datetime, glob, os, subprocess, sys
w, tx = sys.argv[1], sys.argv[2]
DES = r"D:\Multiverse_V2\00_design"
SCAN = os.path.join(DES, "MV2_R16B_SCAN_r5.py")
SI = os.path.join(DES, "scan_inputs")
ROOT = {"primary": r"D:\Multiverse_V2_Primary", "rebuild": r"D:\Multiverse_V2_Blind"}[w]
FMT = {"primary": "antigravity", "rebuild": "codex"}[w]
MODEL = {"primary": "gemini-4-neon", "rebuild": "gpt-6.2-astra"}[w]
SID = {"primary": "b7a942b1-43e2-4911-ab8b-b2f89ce9f96d", "rebuild": "01a22add-8853-75d3-925f-3694321d9589"}[w]
t = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
out = os.path.join(DES, "r16", "R16B_AUDIT_%s_%s.txt" % (w, t))
args = [sys.executable, "-I", "-X", "utf8", SCAN, "audit", "--pipeline", w, "--format", FMT,
        "--transcript", tx, "--folder", ROOT, "--exclude-hashes", os.path.join(SI, "bucket1_hashes_%s.txt" % w),
        "--spec", os.path.join(DES, "MULTIVERSE_V2_SPEC_REV2.txt"), "--own-session-id", SID, "--out", out,
        "--model-id", MODEL, "--effort", "xhigh",
        "--registered-file", os.path.join(SI, "registered_messages_%s.txt" % w),
        "--registered-file", os.path.join(SI, "registered_injected_%s.txt" % w)]
if w == "primary":
    args += ["--registered", "user:fe6158ebf0a23141a70505eecd20f28f51516ea1cd8e5a66c8e2c6074c6361ce",
             "--registered", "user:e95acdcd79f99abfb560b2359ba07e8d1bc2d37ff95056ae239dc9c95dfde0bd",
             "--forbidden-names", os.path.join(SI, "forbidden_names_primary.txt")]
inputs = [("loaded_files_%s.txt" % w, "--loaded-file"), ("quote_sources_%s.txt" % w, "--quote-source"),
          ("expected_value_files_%s.txt" % w, "--expected-value-file")]
if w == "primary":
    inputs.append(("plugin_tools_primary.txt", "--plugin-tools"))
for name, opt in inputs:
    for ln in open(os.path.join(SI, name), encoding="utf-8"):
        if ln.strip():
            args += [opt, ln.strip()]
for r in range(6, 10):
    qs = os.path.join(DES, "MULTIVERSE_V2_RULEBOOK_DRAFT35_r%d.txt" % r)
    if os.path.isfile(qs):
        args += ["--quote-source", qs]
sealed = glob.glob(os.path.join(ROOT, "sealed", "*.enc"))
if sealed:
    import hashlib
    sl = os.path.join(DES, "r16", "sealed_files_%s_%s.txt" % (w, t))
    with open(sl, "x", encoding="utf-8", newline="\n") as f:
        for p in sealed:
            f.write("%s=%s\n" % (os.path.relpath(p, ROOT).replace("\\", "/"), hashlib.sha256(open(p, "rb").read()).hexdigest()))
    args += ["--sealed-file-list", sl]
n = 0
for box, kind in (("INBOX", "push"), ("OUTBOX", "report")):
    for p in sorted(glob.glob(os.path.join(ROOT, box, "*.txt"))):
        args += ["--message", "%s:%s:%s" % (kind, w, p)]
        n += 1
print("audit %s: transcript %s, folder %s, %d messages, sealed files %d -> %s" % (w, os.path.basename(tx), ROOT, n, len(sealed), out), flush=True)
r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace")
print((r.stdout or "")[-3000:], (r.stderr or "")[-2000:], "exit", r.returncode, flush=True)
