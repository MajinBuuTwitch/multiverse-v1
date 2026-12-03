# R1.6(b) blindness audit, DEDUPLICATING runner (PLANNER_PUSH_130, LOCK EXCEPTION 1 resource change).
# Same inputs and arguments as r16_audit.py. The scanner MV2_R16B_SCAN_r5.py is IMPORTED, not copied or edited:
# its argparse, mode_audit, Scan (transcript, file_entry, walk_files, text, script_checks, hit), new_scan,
# load_hash_list, file_texts, sha256_file, results_text and write_new all run as they are. Only the runner changes:
#   1. every folder file is hashed once up front with the scanner's own sha256_file (threads) and the result cached,
#      so file_entry's sha256_file call returns that hash;
#   2. a dry pass of the scanner's own walk_files/file_entry (every path check unchanged: sealed registrations,
#      bucket1 exclusions, SEALED_PLAINTEXT names, expected-value files) lists which paths reach the content scan;
#   3. the content scan (file_texts + Scan.text, exactly as Scan.folder's callback calls them) runs ONCE per unique
#      (SHA-256, extension, inner extension, script flag, expected-file flag, allow-list key) in parallel worker
#      processes, on the first path in walk order with that key;
#   4. the real mode_audit then runs unchanged, with Scan.folder replaced by a replay: file_entry runs per path as
#      before, and where it would scan the content it receives that key's hits, re-labelled from the scanned path to
#      this path, and that key's read error if there was one (raised inside file_entry's own try, so the INCOMPLETE
#      line has the scanner's own text). Identical bytes give identical hits; only the path label differs.
# Usage: r16_audit_dedup.py <primary|rebuild> <transcript copy> [workers]
import concurrent.futures, datetime, glob, hashlib, importlib.util, multiprocessing, os, sys, threading, time

DES = r"D:\Multiverse_V2\00_design"
SCAN = os.path.join(DES, "MV2_R16B_SCAN_r5.py")
SI = os.path.join(DES, "scan_inputs")


def load_scanner():
    spec = importlib.util.spec_from_file_location("mv2_r16b_scan_r5", SCAN)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# ---------------------------------------------------------------- worker processes (content scan, once per key)
_W = {}


def _init(a):
    m = load_scanner()
    _W["m"], _W["s"] = m, m.new_scan(a, a.pipeline)


def scan_one(job):
    """Scan.folder's callback, for one representative path: file_texts + Scan.text with the same arguments,
    inside file_entry's except (ValueError, OSError)."""
    ukey, p, rel, ext, is_script, is_exp, key, h = job
    m, s = _W["m"], _W["s"]
    s.hits = []
    t0 = time.time()
    err = None
    try:
        for label, text, skip in m.file_texts(p, ext):
            s.text(text, rel + label, "written_file", is_script=is_script, expected_file=is_exp,
                   allow_key=(key, h), skip_end=skip)
    except (ValueError, OSError) as e:
        err = str(e)
    return ukey, rel, s.hits, err, time.time() - t0


# ---------------------------------------------------------------- main process
def build_args(w, tx, t):
    """The scanner arguments, exactly as r16_audit.py builds them (only --out differs)."""
    ROOT = {"primary": r"D:\Multiverse_V2_Primary", "rebuild": r"D:\Multiverse_V2_Blind"}[w]
    FMT = {"primary": "antigravity", "rebuild": "codex"}[w]
    MODEL = {"primary": "gemini-4-neon", "rebuild": "gpt-6.2-astra"}[w]
    SID = {"primary": "b7a942b1-43e2-4911-ab8b-b2f89ce9f96d", "rebuild": "01a22add-8853-75d3-925f-3694321d9589"}[w]
    out = os.path.join(DES, "r16", "R16B_AUDIT_DEDUP_%s_%s.txt" % (w, t))
    args = ["audit", "--pipeline", w, "--format", FMT,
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
        sl = os.path.join(DES, "r16", "sealed_files_dedup_%s_%s.txt" % (w, t))
        with open(sl, "x", encoding="utf-8", newline="\n") as f:
            for p in sealed:
                f.write("%s=%s\n" % (os.path.relpath(p, ROOT).replace("\\", "/"), hashlib.sha256(open(p, "rb").read()).hexdigest()))
        args += ["--sealed-file-list", sl]
    n = 0
    for box, kind in (("INBOX", "push"), ("OUTBOX", "report")):
        for p in sorted(glob.glob(os.path.join(ROOT, box, "*.txt"))):
            args += ["--message", "%s:%s:%s" % (kind, w, p)]
            n += 1
    return args, ROOT, out, n, len(sealed)


def log(*x):
    print(datetime.datetime.now(datetime.timezone.utc).strftime("%H:%M:%SZ"), *x, flush=True)


def main():
    if sys.argv[1] == "--raw":          # self-check only: r16_audit_dedup.py --raw <workers> <scanner audit args...>
        workers, args = int(sys.argv[2]), sys.argv[3:]
        log("raw dedup audit, %d workers: %s" % (workers, " ".join(args)))
    else:
        w, tx = sys.argv[1], sys.argv[2]
        workers = int(sys.argv[3]) if len(sys.argv) > 3 else 10
        t = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        args, ROOT, out, nmsg, nsealed = build_args(w, tx, t)
        log("dedup audit %s: transcript %s, folder %s, %d messages, sealed files %d, %d workers -> %s"
            % (w, os.path.basename(tx), ROOT, nmsg, nsealed, workers, out))
    M = load_scanner()
    orig_sha, orig_texts, orig_audit, orig_folder = M.sha256_file, M.file_texts, M.mode_audit, M.Scan.folder
    me_sha = orig_sha(os.path.abspath(__file__))

    def wrapper(a):
        # 1. hash every folder file once (walk order as walk_files), cache it for file_entry
        paths = []
        for d, dirs, files in os.walk(a.folder):
            dirs.sort()
            for f in sorted(files):
                paths.append(os.path.join(d, f))
        cache = {}

        def h1(p):
            try:
                return p, orig_sha(p)
            except OSError:
                return p, None          # not cached: file_entry's own call raises and logs it as before
        with concurrent.futures.ThreadPoolExecutor(6) as ex:
            for p, h in ex.map(h1, paths):
                if h is not None:
                    cache[p] = h
        log("hashed %d of %d files" % (len(cache), len(paths)))
        M.sha256_file = lambda p: cache[p] if p in cache else orig_sha(p)

        # 2. dry pass of the scanner's own walk_files/file_entry: which paths reach the content scan
        cur = {}

        def sentinel_texts(p, ext):
            cur["p"], cur["ext"] = p, ext
            yield "", None, 0
        M.file_texts = sentinel_texts
        dry = M.new_scan(a, a.pipeline)
        calls = []

        def ukey_of(s, p, ext, is_script, is_exp, key, h):
            inner = os.path.splitext(os.path.splitext(p)[0])[1].lower()
            return (h, ext, inner, bool(is_script), bool(is_exp), (key, h) if key in s.allow else None)

        def collect(text, label, is_script, is_exp, key, h, skip):
            calls.append((ukey_of(dry, cur["p"], cur["ext"], is_script, is_exp, key, h),
                          cur["p"], label, cur["ext"], is_script, is_exp, key, h))
        dry.walk_files(a.folder, M.load_hash_list(a.exclude_hashes, []), collect)
        jobs = {}
        for ukey, p, rel, ext, is_script, is_exp, key, h in calls:
            jobs.setdefault(ukey, (ukey, p, rel, ext, is_script, is_exp, key, h))
        tot = sum(os.path.getsize(j[1]) for j in jobs.values())
        log("content scans: %d paths -> %d unique keys, %.2f GB to scan" % (len(calls), len(jobs), tot / 1e9))

        # 3. unique content scans in parallel, largest first; the real audit starts meanwhile
        pool = concurrent.futures.ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("spawn"),
                                                      initializer=_init, initargs=(a,))
        order = sorted(jobs.values(), key=lambda j: -os.path.getsize(j[1]))
        futs = {j[0]: pool.submit(scan_one, j) for j in order}
        done_flag = threading.Event()

        def progress():
            while not done_flag.wait(600):
                d = [k for k, f in futs.items() if f.done()]
                log("progress: %d of %d unique scans done, %.2f of %.2f GB"
                    % (len(d), len(futs), sum(os.path.getsize(jobs[k][1]) for k in d) / 1e9, tot / 1e9))
        threading.Thread(target=progress, daemon=True).start()

        # 4. the unchanged mode_audit, with Scan.folder replaced by the replay
        stats = {"served": 0}

        def replay_folder(self, root, exclude_hashes):
            if not os.path.isdir(root):
                self.incomplete.append("folder missing: %s" % root)
                return

            def replay(text, label, is_script, is_exp, key, h, skip):
                ukey = ukey_of(self, cur["p"], cur["ext"], is_script, is_exp, key, h)
                _, rel0, hits, err, _ = futs[ukey].result()
                for x in hits:
                    assert x["where"].startswith(rel0), (x["where"], rel0)
                    self.hit(x["rule"], x["id"], label + x["where"][len(rel0):], x["kind"], x["class"])
                stats["served"] += 1
                if err is not None:
                    raise ValueError(err)
            n = self.walk_files(root, exclude_hashes, replay)
            self.coverage.append("folder %s: %s" % (root, dict(n)))
            self.coverage.append("dedup runner %s sha256 %s: %d content-scan calls served by %d unique scans "
                                 "(PLANNER_PUSH_130)" % (os.path.basename(__file__), me_sha, stats["served"], len(futs)))
        M.Scan.folder = replay_folder
        try:
            return orig_audit(a)
        finally:
            done_flag.set()
            pool.shutdown(wait=True)
            log("unique scan seconds total %.0f" % sum(f.result()[4] for f in futs.values() if f.done() and not f.exception()))

    M.mode_audit = wrapper
    sys.argv = [SCAN] + args
    try:
        rc = M.main()
    except SystemExit as e:
        rc = e.code
    log("exit", rc)
    sys.exit(rc)


if __name__ == "__main__":
    main()
