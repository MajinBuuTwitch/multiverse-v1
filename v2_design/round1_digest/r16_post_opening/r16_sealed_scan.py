# R1.6(b)'s post-opening scan (PLANNER_PUSH_140 item 2): the scanner MV2_R16B_SCAN_r5.py's own 'sealed' mode, unchanged
# (the dedup runner carries audit mode only), over one pipeline's R1.6(a) transcript copy and its reports, pushes and
# logs up to R9.1, searching for the contents of EVERY file opened at R9.1 (both pipelines' r44d, r86 and r85
# predictions plaintexts). Usage: r16_sealed_scan.py <primary|rebuild>
import datetime, glob, os, subprocess, sys
w = sys.argv[1]
DES = r"D:\Multiverse_V2\00_design"; OPEN = r"D:\MULTIVERSE_RELEASE\v2_design\round1_digest"
ROOT = {"primary": r"D:\Multiverse_V2_Primary", "rebuild": r"D:\Multiverse_V2_Blind"}[w]
FMT = {"primary": "antigravity", "rebuild": "codex"}[w]
TX = {"primary": os.path.join(DES, "r16", "primary_round1_transcript_full_20261202T2153Z.jsonl"),
      "rebuild": os.path.join(DES, "r16", "rebuild_round1_transcript_20261202T2153Z.jsonl")}[w]
t = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
out = os.path.join(DES, "r16", "R16B_SEALED_%s_%s.txt" % (w, t))
args = [sys.executable, "-I", "-B", "-X", "utf8", os.path.join(DES, "MV2_R16B_SCAN_r5.py"), "sealed", "--pipeline", w, "--format", FMT,
        "--transcript", TX, "--out", out]
for p in sorted(glob.glob(os.path.join(OPEN, "r9_1_opened", "r44d_aqual_sealed_*.json"))):
    args += ["--r44d", p]
for p in sorted(glob.glob(os.path.join(OPEN, "r86_opened", "r86_fake_results_sealed_*.json"))):
    args += ["--r86", p]
for p in sorted(glob.glob(os.path.join(OPEN, "r9_1_opened", "r85_predictions_sealed_*.json"))):
    args += ["--r85", p]
texts = sorted(glob.glob(os.path.join(ROOT, "OUTBOX", "*.txt")) + glob.glob(os.path.join(ROOT, "INBOX", "*.txt")) +
               glob.glob(os.path.join(ROOT, "ACTIVITY_LOG.md")) + glob.glob(os.path.join(ROOT, "DEVIATIONS_*.md")) +
               glob.glob(os.path.join(ROOT, "logs", "*")))
for p in texts:
    if os.path.isfile(p):
        args += ["--text", p]
print("sealed scan %s: transcript %s, %d text files, %d sealed inputs -> %s" % (w, os.path.basename(TX), len(texts),
      sum(1 for a in args if a in ("--r44d", "--r86", "--r85")), out), flush=True)
r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace")
print((r.stdout or "")[-2000:], (r.stderr or "")[-2000:], "exit", r.returncode, flush=True)
