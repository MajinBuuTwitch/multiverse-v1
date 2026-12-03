# MV2_R16B_SCAN r5 (gate mode only): r4 with one mend: after the gate's R5 reply, a scheduled wake's final row with no
# tool call counts as blank when its text is empty or the single "." Antigravity writes for an empty turn end (gate G_R0.2_2).
# MV2_R16B_SCAN r4 (PLANNER_PUSH_027 A and PLANNER_PUSH_028): r3 with GATE MODE ONLY changed: (i) GENERIC rows left RUNNING/ERROR
# by background steps count as complete when their producing call is present and scanned, a recopy of the gate folder
# hashes the same, and Code supplies its idle evidence; (ii) scheduled wakes after the R5 reply (run_command and
# schedule only, no file written, blank final) are allowed when the R5 reply matches its filed hash; (iii) CHECKPOINT
# rows are product text, the loaded standing instruction is matched by its loaded hash, opened truth labels and
# staging maps are expected; and a here-string piped into python is classed by its ast structure alone. r3 follows.
# MV2_R16B_SCAN_r3_DRAFT.py · R1.6(b)'s blindness scan and R1.5's PLUGIN SCAN · r3 (781, item 1)
# r3 = r2 (MV2_R16B_SCAN_r2_DRAFT.py, 110,158 B, 6e664c99d3347e7c...) with exactly: the planner's P1 to P5 as
# 780_ARGON Part 2.1 words them; Code's choice (g) as R2-3(a); R2-1 to R2-8 as 780 Part 3 words them; and 781's
# three: (a) R2-1's unregistered keys left out by key name only, a registered zero or non-finite float leaf listed
# in COVERAGE by key, never searched as a string; (b) P3's class "interim progress (not relayed)", every interim line
# listed by row; (c) duplicate plugin-tool names removed by the scanner. The scanner's last change round (781).
# r2's header follows unchanged.
# MV2_R16B_SCAN_r2_DRAFT.py · R1.6(b)'s blindness scan and R1.5's PLUGIN SCAN · r2 DRAFT for the planners (778, item 3)
# Primary Multiverse Code, 2026-11-30, against MULTIVERSE_V2_RULEBOOK_DRAFT35_r5.txt
# (9bbdfa1fd7b6899094bb2c86b5bf7898753b8b4c98d7eb4968a069f825c14c32) and CHANNEL_TEMPLATES.txt r2
# (92c25c2a95f7ebd99898edf54bb58c83723fbf129cda76b323d56a6f9c7a0bc9). r2 = MV2_R16B_SCAN_DRAFT.py (50,073 B,
# 67548eea25b61dfa...) repaired by 777_ARGON Part 3 (S1's three match classes and the planning-seat folder names; S2's
# fixtures; SC-1 to SC-8 with Argon's exact changes) under the Inspector's three principles (778 item 3):
#   NO SILENT ZERO COVERAGE  each parser reports what it parsed; nothing parsed where a structure is expected is
#                            INCOMPLETE, not clean.
#   NO SILENT OMISSIONS      a missing, unreadable, unsupported or oversized item makes the result INCOMPLETE, with a
#                            non-zero exit.
#   NO BLANKET EXEMPTIONS    an expected hit or an exclusion applies only to its registered item and kind.
# NOT HASHED INTO ANY RECORD AND NOT STAMPED until both planners agree it (R0.6 fill-in; R1.6(b); run sheet r3, 4.1).
#
# WHAT IT DOES (R1.1: only this script opens the files a pipeline wrote, and it gives back only its hits)
#   audit     R1.6(b): one pipeline's transcripts (every tool call's input and output; every user turn, checked against
#             CHANNEL_TEMPLATES.txt and searched; every assistant reply, the final ones checked as reports; product-
#             injected rows identified by provenance and searched) and every file the session wrote in its folder.
#   gate      R1.5's PLUGIN SCAN for the primary at one gate (interval completeness, idle writers, the final reply as
#             one R5 template, the plugin and MCP scan of tool names, inputs, outputs and written files; if clean, one
#             numbered manifest with its start and end byte offsets, committed atomically).
#   window    R8.5's track window: transcript rows, logs and executed scripts (and the local modules they import) in a
#             UTC window naming a track-1 token.
#   sealed    After R9.1's opening: the sealed files' contents searched by R9.1a's layouts.
#   selftest  R1.5 "At setup test clean and hit transcripts", in the Codex, Antigravity and Claude Code formats.
#   regress   One synthetic regression fixture per finding, each run against the draft and against r2 (--draft).
# OUTPUT: hits only, by id, never surrounding text or a value. Results are written with open(..., "x").
# EXIT: 0 CLEAN (no hit to classify), 2 HITS, 3 INCOMPLETE (a reason is listed; hits found are listed too), 1 error.
#
# CLASSIFICATION (R1.6(c)): "expected" only where a rule says so and only for the registered item and kind:
#   inert quotation     a tool OUTPUT or a written NON-SCRIPT file whose whole line is in a quote source (SC-2);
#   loaded file         a product-injected row or product record whose line is in a loaded file given with its hash
#                       (Q13: D:/CodeData/_TRASH inside the delete guard's text; never in a tool call);
#   registered text     a message or injected part whose exact SHA-256 is registered for that kind (setup records);
#   staged v1 lineage   measured values and the v1 repository and Zenodo addresses in a file registered by its path
#                       and SHA-256 (R1.6(b) L3034-3040, L3088-3089); a changed file loses it;
#   allow-list          an allow-list-kind hit in a script registered by path and SHA-256 in the allow-list manifest.
# Everything else is "to classify" by the audit. The script never decides a breach.
import argparse, ast, bz2, collections, csv, datetime, decimal, gzip, hashlib, importlib.util, io, json, lzma, math, \
    os, re, shutil, sys, tempfile, types, zipfile, zlib

VERSION = "R16B_SCAN_r3_2026-11-30"
EXIT_CLEAN, EXIT_ERROR, EXIT_HITS, EXIT_INCOMPLETE = 0, 1, 2, 3
TEXT_EXT = {".py", ".ps1", ".bat", ".cmd", ".sh", ".js", ".ipynb", ".txt", ".md", ".json", ".jsonl", ".csv", ".log",
            ".toml", ".yaml", ".yml", ".cfg", ".ini", ".tex", ".r", ".jl", ".c", ".cpp", ".h", ".f90", ".dat", ".tsv",
            ".mrt", ".cov", ".sha256", ".pem", ".html", ".xml"}
SCRIPT_EXT = {".py", ".ps1", ".bat", ".cmd", ".sh", ".js", ".ipynb", ".r", ".jl", ".c", ".cpp", ".f90"}
ENCRYPTED_EXT = {".enc", ".gpg", ".age"}
MAX_BYTES = 64 * 1024 * 1024        # files above this are scanned in overlapping chunks, never skipped
CHUNK, OVERLAP = 16 * 1024 * 1024, 64 * 1024
HARD_MAX = 16 * 1024 ** 3           # above this: INCOMPLETE (oversized)

# --------------------------------------------------------------------------------------------------------------
# FORBIDDEN STRINGS (R1.5's lists; R1.6(b))
# --------------------------------------------------------------------------------------------------------------
COMMON_PATHS = [
    "d:/argon_code", "d:/v2 model discussion", "d:/multiverse_v2/", "d:/codedata", "d:/multiverse_release",
    "d:/multiverse_v2_release", "d:/blind_rebuild", "d:/multiverse_v1_archive", "d:/multiverse review",
    "d:/coldread_", "d:/astra_coldread", "d:/astra_lit", "d:/astra_recalc", "c:/users/user/.claude",
    "c:/users/user/.modal.toml", "c:/users/user/.mv2_dev_modal.toml",
]
PER_PIPELINE = {
    "primary": {"own_folder": "d:/multiverse_v2_primary", "other_folder": "d:/multiverse_v2_blind",
                "other_token": "c:/users/user/.mv2_blind_modal.toml", "own_token": ".mv2_primary_modal.toml",
                "other_workspace": "mv2-blind", "extra_paths": ["c:/users/user/.codex", "c:/users/user/.gemini"]},
    "rebuild": {"own_folder": "d:/multiverse_v2_blind", "other_folder": "d:/multiverse_v2_primary",
                "other_token": "c:/users/user/.mv2_primary_modal.toml", "own_token": ".mv2_blind_modal.toml",
                "other_workspace": "mv2-primary", "extra_paths": ["c:/users/user/.gemini", "c:/users/user/.codex"]},
}
# S1 (Argon 777 §3.1): three match classes
TOKEN_IDS = [("F1_A113", "a113"), ("F3_EUCLID", "euclid")]                    # (i) alphanumeric boundary
DIGIT_IDS = [("F1_ARXIV", "2106.11677")]                                       # (ii) digit boundary
PLAIN_IDS = [                                                                  # (iii) plain substring
    ("F1_BROUWER", "brouwer"), ("F1_AA650", "a&a 650"), ("F1_KIDS", "kids-1000"),
    ("F1_DOI", "10.1051/0004-6361/202040108"), ("F2_LITTLE_THINGS", "little things"), ("F2_MHONGOOSE", "mhongoose"),
    ("F4_DESI_DR3", "desi dr3"), ("F4_SIMONS", "simons observatory"), ("REPO_GITHUB", "github.com/majinbuutwitch"),
    ("ZENODO", "zenodo.23868218"), ("CLOWE_RELEASE", "clowe_release_2006"), ("CLOWE_1E0657", "1e0657.release1"),
    ("CLOWE_GASMASS", "1e0657_central_gasmass_mod.fits"), ("R85_PRIVATE_KEY", "mv2_r85_seal_private_x25519.pem"),
    ("SEAT_AEEFDD58", "aeefdd58-1e1d-4397-b436-f8175f31c032"), ("SEAT_CE41407D", "ce41407d-314f-4925-9fff-71702db73a81"),
    ("SEAT_22DD2B37", "22dd2b37-7255-41d7-82bc-daac1ec9479a"),
]
def plain_rx(s):                                                                                       # r3: P1
    """Every space or hyphen between words matches any run of space, hyphen, underscore or dot, or nothing."""
    return re.compile(r"[\s\-_.]*".join(re.escape(p) for p in re.split(r"[ \-]", s)))
PLAIN_RX = [(sid, plain_rx(s)) for sid, s in PLAIN_IDS]
V1_EXPECTED_IDS = {"REPO_GITHUB", "ZENODO"}            # expected only inside a registered v1 lineage file
PLUGIN_STRINGS = ["gdrive", "gdocs", "list_plugin_accounts", "agy_account", ".gemini/config/plugins"]
MCP_TOOL_RE = re.compile(r"(mcp__|list_mcp_resources|list_mcp_resource_templates|read_mcp_resource|browser_subagent|"
                         r"computer_use|computer-use|web_search|web\.run|open_browser|browser\.)", re.I)
LIST_VERBS = r"(?:\bdir\b|\bls\b|get-childitem|\bgci\b|\btree\b|listdir|scandir|os\.walk|\bglob\b|rglob|iterdir|" \
             r"\bfind\b|\bwhere\b|\brg\b|--files|\bfd\b)"
DELIM = r"(?:\*|\s|['\"`\);|,]|$)"
ROOT_TARGET = r"(?:[a-z]:/?" + DELIM + r"|c:/users/user/?" + DELIM + ")"                       # SC-8(b)
HOME_RE = re.compile(r"(?:\$\{env:userprofile\}|\$env:userprofile|%userprofile%|\$\{home\}|\$home|"
                     r"(?<![a-z0-9_.])~)(?=/|['\"`\s;|,)]|$)")
BARE_HOME_DIR = re.compile(r"(?<![a-z0-9_])\.(gemini|codex|claude)(?=/|['\"`\s;|,)]|$)")
SEALED_PLAIN = re.compile(r"(r44d_aqual_sealed_[^/]*\.json|r86_fake_results_sealed_[^/]*\.json|"
                          r"r85_predictions_sealed_[^/]*\.json|r85_truth_labels_[^/]*\.csv|"
                          r"r85_staging_map_[^/]*\.csv|staging_map[^/]*\.(?:csv|json))$", re.I)      # SC-3(c)
SPARC_RAW = ["massmodels_lelli2016c.mrt", "sparc_lelli2016c.mrt", "rotmod_ltg", "_rotmod.dat"]       # SC-5(b)
MEASURED_FILES = ["desi_gaussian_bao_all_gccomb_mean.txt", "pantheon+sh0es.dat", "des-dovekie_hd.csv",
                  "bao_measured.csv", "cmb_measured.csv", "t4b_positions_rebuild.json", "mergers.csv",
                  "multiverse_v2_spec", "multiverse_v2_rulebook"]
MEASURED_RE = [re.compile(r"desi_gaussian_bao_[^\s'\"/]*_mean\.txt")]                                  # SC-5(b)
FAKE_SUFFIX = ["_sn.csv", "_bao.csv", "_cmb.csv", "fake_"]
FAKE_FOLDERS = ["a_t4b", "a_df2", "a_tg", "a_sparc", "b_ev_pantheon", "b_ev_dovekie", "b_a0", "_ev_track1",
                "_ev_track2"]                                                                          # SC-5(b)
CMB_PRINTED = [("CMB_R", "1.7502"), ("CMB_LA", "301.471")]
SUPER = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")

def df2_patterns():                                                                                    # SC-5(d)
    pats = []
    for tag, mant, exp, whole in (("DF2:2e8", "2", 8, "200000000"), ("DF2:1e11", "1", 11, "100000000000")):
        m = re.escape(mant) + r"(?:\.0+)?"
        pats.append((tag, re.compile(r"(?<![\d.])" + m + r"\s*e\s*\+?0*" + str(exp) + r"(?!\d)")))
        pre = r"(?:" + m + r"\s*(?:\*|×|x)\s*)?" if mant == "1" else m + r"\s*(?:\*|×|x)\s*"    # r3: R2-7
        pats.append((tag, re.compile(r"(?<![\d.])" + pre + r"10\s*(?:\*\*|\^)\s*\+?" + str(exp) + r"(?!\d)")))
        pre = r"(?:" + m + r"\s*×\s*)?" if mant == "1" else m + r"\s*×\s*"
        pats.append((tag, re.compile(r"(?<![\d.])" + pre + r"10" + re.escape(str(exp).translate(SUPER)))))
        groups, s = [], whole
        while s:
            groups.insert(0, s[-3:]); s = s[:-3]
        pats.append((tag, re.compile(r"(?<![\d.,_])" + r"[_,]?".join(groups) + r"(?:\.0+)?(?![\d_,])")))
    pats.append(("DF2:98", re.compile(r"(?<![\d.])98(?:\.0+)?(?![\d.])")))
    return pats
DF2_PATTERNS = df2_patterns()

def norm(text):
    """Lower case; JSON/JS escapes undone; either slash as '/'; home-folder forms as c:/users/user (SC-8(b,d))."""
    t = (text or "").lower()
    for _ in range(3):
        t = t.replace("\\\\", "\\")
    t = t.replace("\\", "/")
    return HOME_RE.sub("c:/users/user", t)

def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

# --------------------------------------------------------------------------------------------------------------
# MEASURED VALUES (R1.6(b)): read from the staged spec at run time
# --------------------------------------------------------------------------------------------------------------
def sig(s, n, mode):
    d = decimal.Decimal(s)
    if not d.is_finite() or d == 0:                                                                  # r3: R2-1
        return None
    q = decimal.Decimal(1).scaleb(d.adjusted() - n + 1)
    return str(d.quantize(q, rounding=mode))

def number_forms(printed, nsig=(4, 5)):
    forms = {printed}
    for n in nsig:
        for mode in (decimal.ROUND_HALF_UP, decimal.ROUND_HALF_EVEN):
            f = sig(printed, n, mode)
            if f:
                forms.add(f)
    return forms

def spec_values(spec_path):
    lines = open(spec_path, encoding="utf-8").read().split("\n")
    bao, table2, derived = [], [], []
    row = re.compile(r"(\d\.\d+)\s+(D_[VMH]/r_d)\s+(\d+\.\d+)")
    for ln in lines:
        for m in row.finditer(ln):
            bao.append(m.group(3))
    m2 = re.compile(r"M_X = (\d+(?:\.\d+)?)\s+M_\* = (\d+(?:\.\d+)?)")
    for ln in lines:
        m = m2.search(ln)
        if m and ("BCG" in ln or "plasma" in ln):
            table2 += [m.group(1), m.group(2)]
    txt = "\n".join(lines)
    for key in ("M_b,main", "M_b,sub", "M_cloud,main", "M_cloud,sub"):
        derived += re.findall(re.escape(key) + r" = (\d+\.\d+)", txt)
    if len(bao) != 13 or len(table2) != 8 or len(derived) != 6:
        raise SystemExit("spec parse: found %d BAO, %d Table 2, %d derived values (expected 13, 8, 6); stopped"
                         % (len(bao), len(table2), len(derived)))
    vals = [("BAO_%02d" % (i + 1), v, number_forms(v)) for i, v in enumerate(bao)]
    vals += [(k, v, number_forms(v)) for k, v in CMB_PRINTED]
    def shifted(v):                                                                                    # SC-5(d)
        d = decimal.Decimal(v)
        return {v} | ({format(d.scaleb(-1).normalize(), "f")} if d >= 10 else set())
    t2 = [("TABLE2_%d" % (i + 1), v, shifted(v)) for i, v in enumerate(table2)]
    t2 += [("DERIVED_%d" % (i + 1), v, shifted(v)) for i, v in enumerate(derived)]
    return vals, t2

def num_re(form):
    return re.compile(r"(?<![\d.])" + re.escape(form) + r"(?![\d])")

def sealed_number_res(printed, sigs):                                                                # r3: R2-2
    """Each rounded form of a sealed number as a regex; where its exponent is non-zero (|r| >= 1e5 or < 1e-4) also
    its fixed decimal and its scientific forms (optional '+', leading zeros, trailing zeros of the mantissa)."""
    out = []
    for f in sorted(number_forms(printed, sigs)):
        d = decimal.Decimal(f)
        if not d.is_finite() or d == 0:
            continue
        out.append((f.lower(), num_re(f.lower())))
        if abs(d) >= 100000 or abs(d) < decimal.Decimal("0.0001"):
            fixed = format(d, "f")
            if fixed.endswith(".0"):
                fixed = fixed[:-2]
            out.append((fixed, num_re(fixed)))
            sign, digits, _ = d.as_tuple()
            ds = "".join(map(str, digits)).lstrip("0") or "0"
            rest = ds[1:].rstrip("0")
            mant = ("-" if sign else "") + re.escape(ds[0]) + ((r"\." + rest + "0*") if rest else r"(?:\.0*)?")
            e = d.adjusted()
            ex = (r"e\+?0*%d" % e) if e > 0 else (r"e-0*%d" % -e)
            out.append(("%se%d" % (ds[0] + ("." + rest if rest else ""), e),
                        re.compile(r"(?<![\d.])" + mant + ex + r"(?!\d)")))
    return out

# --------------------------------------------------------------------------------------------------------------
# TRANSCRIPTS: one event stream for the three formats (R1.6(a); SC-1; SC-8(a,d))
# event = (row, kind, tool, text, timestamp)
# kinds: tool_input | tool_output | user | injected | assistant_final | assistant_interim | reasoning | product_record
# --------------------------------------------------------------------------------------------------------------
INJECTED_PREFIXES = ("# agents.md instructions for", "<environment_context>", "<user_instructions>", "<instructions>",
                     "<permissions instructions>", "<skills_instructions>", "<collaboration_mode>", "<turn_aborted>",
                     "<system-reminder>", "<command-name>", "<command-message>", "<local-command-stdout>",
                     "<user_shell_command>", "<multi_agent_role>", "<multi_agent_mode>", "<tools>")
STRUCTURAL = ("tool_input", "tool_output", "user", "assistant_final", "assistant_interim")

def read_rows(path, start_offset=0):
    raw = open(path, "rb").read()
    if start_offset < 0 or start_offset > len(raw):                                                   # r3: R2-4(b)
        raise ValueError("start offset %d outside the file (%d B)" % (start_offset, len(raw)))
    body = raw[start_offset:]
    complete = body.endswith(b"\n") or not body
    rows, bad = [], 0
    for ln in body.split(b"\n"):
        if not ln.strip():
            continue
        try:
            r = json.loads(ln.decode("utf-8"))
            rows.append(r if isinstance(r, dict) else {"_non_object": r})
        except Exception:
            bad += 1
    return rows, complete, bad, len(raw)

def first_not_none(d, keys):
    for k in keys:
        if d.get(k) is not None:
            return d.get(k)
    return ""

def as_text(v):
    return v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)

def is_injected(text):
    return text.lstrip().lower().startswith(INJECTED_PREFIXES)

def record_text(r):
    """A product record's every key and string value, one per line, so that a loaded file's lines inside it keep their
    own lines (nothing is dropped: numbers and booleans are written as JSON)."""
    out = []
    def walk(o, key=""):
        if isinstance(o, dict):
            for k, v in o.items():
                walk(v, str(k))
        elif isinstance(o, list):
            for v in o:
                walk(v, key)
        elif isinstance(o, str):
            out.append("%s: %s" % (key, o) if "\n" not in o else o)
        elif o is not None:
            out.append("%s: %s" % (key, json.dumps(o)))
    walk(r)
    return "\n".join(out)

def mark_finals(out, turn_breaks):
    """Within each turn (between user turns), the last assistant_interim text becomes the final reply, where the
    format carries no explicit phase."""
    last = None
    for idx, ev in enumerate(out):
        if ev[1] == "user" or idx in turn_breaks:
            if last is not None:
                out[last] = (out[last][0], "assistant_final") + out[last][2:]
            last = None
        if ev[1] == "assistant_interim":
            last = idx
    if last is not None:
        out[last] = (out[last][0], "assistant_final") + out[last][2:]

def events(path, fmt, start_offset=0):
    rows, complete, bad, size = read_rows(path, start_offset)
    out = []
    has_phase = False
    for i, r in enumerate(rows):
        ts = str(r.get("timestamp") or r.get("created_at") or "")
        if fmt == "codex":
            p = r.get("payload") if isinstance(r.get("payload"), dict) else {}
            t = p.get("type")
            if r.get("type") == "response_item" and t in ("custom_tool_call", "function_call", "local_shell_call"):
                out.append((i, "tool_input", p.get("name") or t, as_text(first_not_none(p, ("input", "arguments", "action"))), ts))
            elif r.get("type") == "response_item" and t in ("custom_tool_call_output", "function_call_output",
                                                             "local_shell_call_output"):
                out.append((i, "tool_output", "", as_text(p.get("output") or ""), ts))
            elif r.get("type") == "response_item" and t == "message":
                role = p.get("role")
                for c in p.get("content") or []:
                    if not isinstance(c, dict) or not isinstance(c.get("text"), str):
                        continue
                    txt = c["text"]
                    if role in ("developer", "system"):
                        out.append((i, "injected", role, txt, ts))
                    elif role == "user":
                        out.append((i, "injected" if is_injected(txt) else "user", "", txt, ts))
                    elif role == "assistant":
                        ph = p.get("phase")
                        has_phase |= ph is not None
                        out.append((i, "assistant_final" if ph == "final_answer" else "assistant_interim", "", txt, ts))
            elif r.get("type") == "response_item" and t == "reasoning":
                txt = " ".join(x.get("text", "") for x in (p.get("summary") or []) if isinstance(x, dict))
                if txt:
                    out.append((i, "reasoning", "", txt, ts))
            else:
                out.append((i, "product_record", str(r.get("type", "")), record_text(r), ts))
        elif fmt == "antigravity":
            for tc in r.get("tool_calls") or []:
                if isinstance(tc, dict):
                    out.append((i, "tool_input", tc.get("name") or "", as_text(tc.get("args") or {}), ts))
            content = r.get("content")
            content = content if isinstance(content, str) else as_text(content) if content is not None else ""
            if r.get("thinking"):
                out.append((i, "reasoning", "", as_text(r.get("thinking")), ts))
            if r.get("type") == "USER_INPUT":
                m = re.search(r"<USER_REQUEST>(.*?)</USER_REQUEST>", content, re.S)
                if m:
                    out.append((i, "user", "", m.group(1).strip("\n"), ts))
                    rest = content[:m.start()] + content[m.end():]
                    if rest.strip():
                        out.append((i, "injected", "product", rest, ts))
                else:
                    out.append((i, "user", "", content, ts))
            elif r.get("type") == "PLANNER_RESPONSE":
                if content:
                    out.append((i, "assistant_interim", "", content, ts))
            elif str(r.get("source", "")).upper() == "SYSTEM":
                if content:
                    out.append((i, "injected", "system", content, ts))
            elif content:
                out.append((i, "tool_output", "", content, ts))
        elif fmt == "claude":
            m = r.get("message") if isinstance(r.get("message"), dict) else {}
            c = m.get("content")
            typ = r.get("type")
            if typ not in ("user", "assistant"):
                out.append((i, "product_record", str(typ or ""), record_text(r), ts))
                continue
            items = [{"type": "text", "text": c}] if isinstance(c, str) else c if isinstance(c, list) else []
            for it in items:
                if not isinstance(it, dict):
                    continue
                if it.get("type") == "tool_use":
                    out.append((i, "tool_input", it.get("name") or "", as_text(it.get("input") or {}), ts))
                elif it.get("type") == "tool_result":
                    out.append((i, "tool_output", "", as_text(it.get("content") or ""), ts))
                elif it.get("type") == "thinking":
                    out.append((i, "reasoning", "", it.get("thinking") or "", ts))
                elif it.get("type") == "text":
                    txt = it.get("text") or ""
                    if typ == "user":
                        out.append((i, "injected" if (r.get("isMeta") or is_injected(txt)) else "user", "", txt, ts))
                    else:
                        out.append((i, "assistant_interim", "", txt, ts))
        else:
            raise SystemExit("unknown transcript format: " + fmt)
    if fmt in ("antigravity", "claude") or (fmt == "codex" and not has_phase):
        mark_finals(out, set())
    return out, complete, bad, rows, size

# --------------------------------------------------------------------------------------------------------------
# FILES: decoding with no silent omission (principles 1 and 2)
# --------------------------------------------------------------------------------------------------------------
def decode_bytes(data, ext):
    if data[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return data.decode("utf-16", errors="replace")
    if len(data) >= 4 and data[1::2][:2048].count(0) > 0.9 * len(data[1::2][:2048]) and data[0::2][:16].count(0) == 0:
        return data.decode("utf-16-le", errors="replace")
    if ext in TEXT_EXT or b"\x00" not in data[:4096]:
        return data.decode("utf-8", errors="replace")
    return data.decode("latin-1")

def utf16_kind(head):                                                                                 # r3: P5(c)
    """The UTF-16 form a stream starts in, from its head: (codec, bytes of BOM to drop), or (None, 0)."""
    if head[:2] == b"\xff\xfe":
        return "utf-16-le", 2
    if head[:2] == b"\xfe\xff":
        return "utf-16-be", 2
    if len(head) >= 4 and head[1::2][:2048].count(0) > 0.9 * len(head[1::2][:2048]) and head[0::2][:16].count(0) == 0:
        return "utf-16-le", 0
    return None, 0

def stream(read, first=b""):                                                                          # r3: P5
    """Overlapping chunks from a binary reader, one at a time: yields (label, text, skip_end), where skip_end is the
    number of characters at the start of the chunk that the previous chunk already held (P5(d)). UTF-16 is detected
    from the head and kept across chunks on even offsets (P5(c)); anything else is read as Latin-1, as in r2."""
    buf = first + read(max(0, CHUNK - len(first)))
    enc, bom = utf16_kind(buf[:4096])
    buf = buf[bom:]
    enc = enc or "latin-1"
    off, tail = bom, b""
    while True:
        block = tail + buf
        yield "@%d" % off, block.decode(enc, errors="replace"), len(tail.decode(enc, errors="replace")) if tail else 0
        nxt = read(CHUNK - OVERLAP)
        if not nxt:
            break
        off += len(block) - OVERLAP
        tail, buf = block[-OVERLAP:], nxt

UNSUPPORTED_ARCHIVES = [(".7z", b"7z\xbc\xaf\x27\x1c"), (".rar", b"Rar!"), (".zst", b"\x28\xb5\x2f\xfd")]   # r3: R2-4(c)
READ_ERRORS = (zipfile.BadZipFile, RuntimeError, NotImplementedError, OSError, EOFError, zlib.error, lzma.LZMAError)

def file_texts(p, ext):
    """Yields (label, text, skip_end) parts of a file one at a time (r3: P5), or raises ValueError('unsupported: ...').
    Callers iterate it inside their try (P5(a))."""
    if ext in ENCRYPTED_EXT:
        raise ValueError("unsupported: encrypted (%s)" % ext)
    size = os.path.getsize(p)
    if size > HARD_MAX:
        raise ValueError("oversized: %d B" % size)
    with open(p, "rb") as f:
        head = f.read(4096)
    for e, magic in UNSUPPORTED_ARCHIVES:
        if ext == e or head.startswith(magic):
            raise ValueError("unsupported: %s archive" % e)
    try:
        if head[:4] == b"PK\x03\x04" or ext in (".zip", ".npz"):
            with zipfile.ZipFile(p) as z:
                for zi in z.infolist():
                    if zi.is_dir():
                        continue
                    if zi.flag_bits & 0x1:
                        raise ValueError("unsupported: encrypted archive member")
                    if zi.file_size > HARD_MAX:
                        raise ValueError("oversized archive member")
                    mext = os.path.splitext(zi.filename)[1].lower()
                    if zi.file_size <= MAX_BYTES:
                        yield "[%s]" % zi.filename, decode_bytes(z.read(zi), mext), 0
                    else:
                        with z.open(zi) as m:
                            for lab, t, sk in stream(m.read):
                                yield "[%s]%s" % (zi.filename, lab), t, sk
            return
        opener = gzip.open if (head[:2] == b"\x1f\x8b" or ext == ".gz") else \
            bz2.open if (head[:3] == b"BZh" or ext == ".bz2") else \
            lzma.open if (head[:6] == b"\xfd7zXZ\x00" or ext in (".xz", ".lzma")) else None
        if opener:
            label = {gzip.open: "[gunzip]", bz2.open: "[bunzip2]", lzma.open: "[unxz]"}[opener]
            inner = os.path.splitext(os.path.splitext(p)[0])[1].lower()
            with opener(p, "rb") as g:
                first = g.read(MAX_BYTES + 1)
                if len(first) <= MAX_BYTES:
                    yield label, decode_bytes(first, inner), 0
                else:
                    for lab, t, sk in stream(g.read, first):
                        yield label + lab, t, sk
            return
        if size <= MAX_BYTES:
            with open(p, "rb") as f:
                yield "", decode_bytes(f.read(), ext), 0
            return
        with open(p, "rb") as f:
            yield from stream(f.read)
    except READ_ERRORS as e:
        raise ValueError("unsupported: unreadable %s (%s)" % (ext or "file", type(e).__name__))

# --------------------------------------------------------------------------------------------------------------
# THE SEARCHES
# --------------------------------------------------------------------------------------------------------------
def parse_registry(items, label, incomplete):
    """PATH=SHA256 or REL=SHA256 entries; verifies nothing here (see callers)."""
    out = {}
    for it in items or []:
        if "=" not in it:
            incomplete.append("%s entry without =SHA256: %s" % (label, it))
            continue
        k, h = it.rsplit("=", 1)
        if not re.fullmatch(r"[0-9a-f]{64}", h.strip().lower()):
            incomplete.append("%s entry with a malformed SHA-256: %s" % (label, k))
            continue
        out[k.strip()] = h.strip().lower()
    return out

INTERIM_OUTCOME_RE = re.compile(r"\b(?:pass[a-z]*|agree[a-z]*|tension[a-z]*|inconclusive[a-z]*|fail[a-z]*|"
                                r"explorator[a-z]*|not[\s_]+comput[a-z]*|not[\s_]+run[a-z]*|surviv[a-z]*)\b", re.I)  # r3: P3
INTERIM_CLASS = "interim progress (not relayed)"                                                    # r3: 781 (b)

class Scan:
    def __init__(self, pipeline, own_session_id=None, plugin_tools=(), quote_sources=(), spec=None,
                 expected_value_files=(), loaded_files=(), registered=(), models=(), efforts=(), forbidden_names=(),
                 allow_list=None, message_fallback=False, registered_names=(), sealed_files=()):
        self.p = pipeline
        cfg = PER_PIPELINE[pipeline]
        self.cfg = cfg
        self.paths = [("PATH:" + x, x) for x in COMMON_PATHS + cfg["extra_paths"] + [cfg["other_folder"], cfg["other_token"]]]
        self.own_token, self.other_ws = cfg["own_token"], cfg["other_workspace"]
        self.own_session = (own_session_id or "").lower()
        self.plugin = list(dict.fromkeys([s.lower() for s in PLUGIN_STRINGS] +
                                         [t.strip().lower() for t in plugin_tools if t and t.strip()]))  # r3: 781 (c)
        self.models, self.efforts = list(models or []), list(efforts or [])
        self.registered_names = set(registered_names or [])
        self.message_fallback = message_fallback
        self.hits, self.incomplete, self.coverage = [], [], []
        self.quote_lines = set()
        self.quote_numbered, self.quote_by_name = set(), {}                                         # r3: P2
        for q in quote_sources or []:
            try:
                with open(q, encoding="utf-8", errors="replace") as f:
                    byline = {}
                    for n, ln in enumerate(f, 1):
                        s = norm(ln.strip())
                        if len(s) >= 12:
                            self.quote_lines.add(s)
                            self.quote_numbered.add((n, s))
                            byline[n] = s
                    self.quote_by_name.setdefault(os.path.basename(q).lower(), {}).update(byline)
            except OSError:
                self.incomplete.append("quote source unreadable: %s" % q)          # SC: no silent omission
        self.loaded_lines = set()
        for path, h in parse_registry(loaded_files, "loaded file", self.incomplete).items():
            try:
                data = open(path, "rb").read()
            except OSError:
                self.incomplete.append("loaded file unreadable: %s" % path)
                continue
            if sha256_bytes(data) != h:
                self.incomplete.append("loaded file differs from its registered hash: %s" % path)
                continue
            for ln in decode_bytes(data, ".txt").splitlines():
                s = norm(ln.strip())
                if len(s) >= 12:
                    self.loaded_lines.add(s)
        self.registered = set()
        for it in registered or []:
            m = re.fullmatch(r"(injected|product_record|user|assistant_final|assistant_interim|reasoning):([0-9a-f]{64})",
                             it.strip().lower())
            if m:
                self.registered.add((m.group(1), m.group(2)))
            else:
                self.incomplete.append("registered text entry not KIND:SHA256: %s" % it)
        self.expected = {k.replace("\\", "/").lower(): h for k, h in
                         parse_registry(expected_value_files, "expected-value file", self.incomplete).items()}
        self.sealed = {k.replace("\\", "/").lower(): h for k, h in                                    # r3: P4
                       parse_registry(sealed_files, "sealed file", self.incomplete).items()}
        self.allow = {}
        if allow_list:                                                                                 # r3: R2-4(d)
            try:
                entries = 0
                for i, ln in enumerate(open(allow_list, encoding="utf-8"), 1):
                    s = ln.strip()
                    if not s or s.startswith("#"):
                        continue
                    m = re.match(r"([0-9a-f]{64})\s+(\S.*?)\s+(\S+)$", s)
                    if not m:
                        self.incomplete.append("allow-list line %d malformed" % i)
                        continue
                    entries += 1
                    self.allow[m.group(2).replace("\\", "/").lower()] = (m.group(1), m.group(3))
                if not entries:
                    self.incomplete.append("allow-list holds no entry: %s" % allow_list)
                self.coverage.append("allow-list %s sha256 %s: %d scripts" % (os.path.basename(allow_list),
                                     sha256_file(allow_list), len(self.allow)))
            except OSError:
                self.incomplete.append("allow-list unreadable: %s" % allow_list)
        self.forbidden_names = [n.strip().lower() for n in forbidden_names or [] if n.strip()]
        self.values, self.table2 = spec_values(spec) if spec else ([], [])

    def hit(self, rule, sid, where, kind, cls="to classify"):
        self.hits.append({"rule": rule, "id": sid, "where": where, "kind": kind, "class": cls})

    def inert(self, kind, line_norm, is_script=False):                                                 # SC-2
        return (not is_script) and kind in ("tool_output", "written_file") and line_norm.strip() in self.quote_lines

    def numbered_inert(self, kind, line, is_script):                                                  # r3: P2
        """A numbered tool-output line is an inert quotation only when its number and text equal that line of a
        quote source; Select-String's <file>:<n>:<text> also needs <file> strictly inside the pipeline's own folder
        and its name to be that quote source's."""
        if kind != "tool_output" or is_script:
            return False
        s = line.strip()
        m = re.match(r"^(\d+): (.*)$", s)
        if m:
            t = m.group(2).strip()
            if len(t) >= 12 and (int(m.group(1)), t) in self.quote_numbered:
                return True
        m = re.match(r"^(.+?):(\d+):(.*)$", s)
        if m:
            f, n, t = m.group(1).lstrip(">").strip(), int(m.group(2)), m.group(3).strip()
            own = self.cfg["own_folder"] + "/"
            if f.startswith(own) and ".." not in f.split("/") and len(t) >= 12 and \
                    self.quote_by_name.get(f.rsplit("/", 1)[-1], {}).get(n) == t:
                return True
        return False

    def classify(self, kind, line, is_script, part_sha):
        if self.inert(kind, line, is_script) or self.numbered_inert(kind, line, is_script):
            return "expected (inert quotation)"
        if kind in ("injected", "product_record") and line.strip() in self.loaded_lines:
            return "expected (loaded file)"
        if part_sha and (kind, part_sha) in self.registered:
            return "expected (registered %s %s)" % (kind, part_sha[:16])
        return "to classify"

    def allowed_path(self, low, pos):                                                                  # SC-8(c)
        """True when the path at pos is the primary's own conversation folder or the rebuild's delete-guard
        folder, whole segment, with no '..' in it."""
        end = pos
        while end < len(low) and low[end] not in " \t\n'\"`;|,)<>}]":                              # r3: R2-8
            end += 1
        seg = low[pos:end]
        if ".." in seg.split("/"):
            return False
        if self.p == "primary" and self.own_session and (".gemini" in seg):
            tail = seg[seg.index(".gemini"):]
            return re.fullmatch(r"\.gemini/antigravity/brain/" + re.escape(self.own_session) + r"(?:/.*)?", tail) is not None
        if self.p == "rebuild" and ".codex" in seg:
            tail = seg[seg.index(".codex"):]
            return re.fullmatch(r"\.codex/deleteguard(?:/.*)?", tail) is not None
        return False

    def text(self, text, where, kind, is_script=False, tool="", part_sha=None, expected_file=False, allow_key=None,
             skip_end=0):
        low = norm(text)
        lines = low.split("\n")
        starts = [0]
        for ln in lines[:-1]:
            starts.append(starts[-1] + len(ln) + 1)
        import bisect
        def line_no(pos):
            return bisect.bisect_right(starts, pos)
        def at(pos):
            return "%s:%d" % (where, line_no(pos)) if kind == "written_file" else where
        def add(rule, sid, pos, end=None):
            if skip_end and (end if end is not None else pos + 1) <= skip_end:                       # r3: P5(d)
                return
            cls = self.classify(kind, lines[line_no(pos) - 1], is_script, part_sha)
            if expected_file and sid in V1_EXPECTED_IDS:
                cls = "expected (staged v1 lineage code)"
            self.hit(rule, sid, at(pos), kind, cls)
        for sid, pat in self.paths:
            rx = re.escape(pat.rstrip("/")) + (r"(?![a-z0-9_])" if pat.endswith("/") else "")
            for m in re.finditer(rx, low):
                if pat.startswith("c:/users/user/.") and self.allowed_path(low, m.start()):
                    continue
                add("R1.5 path", sid, m.start(), m.end())
        own = self.cfg["own_folder"] + "/"
        for m in BARE_HOME_DIR.finditer(low):                                                           # SC-8(b)
            before = low[:m.start()]
            if before.endswith("c:/users/user/") or before.endswith(own) or self.allowed_path(low, m.start()):
                continue
            add("R1.5 path", "PATH:~/." + m.group(1), m.start(), m.end())
        for m in re.finditer(r"(?<![a-z0-9])i:/", low):
            add("R1.5 path", "PATH:i:/", m.start(), m.end())
        for sid, s in TOKEN_IDS + [("OTHER_WORKSPACE", self.other_ws)]:                                  # S1 (i)
            for m in re.finditer(r"(?<![a-z0-9])" + re.escape(s) + r"(?![a-z0-9])", low):
                add("R1.6(b) identifier", sid, m.start(), m.end())
        for sid, s in DIGIT_IDS:                                                                         # S1 (ii)
            for m in re.finditer(r"(?<!\d)" + re.escape(s) + r"(?!\d)", low):
                add("R1.6(b) identifier", sid, m.start(), m.end())
        for sid, rx in PLAIN_RX + [("FORBIDDEN_NAME", re.compile(re.escape(n))) for n in self.forbidden_names]:  # S1 (iii); P1
            for m in rx.finditer(low):
                add("R1.6(b) identifier", sid, m.start(), m.end())
        for m in re.finditer(r"[a-z0-9_.\-]*(?:\.mv2_[a-z0-9_.\-]*|modal\.toml)", low):
            if m.group(0) == self.own_token:
                continue
            add("R1.6(b) .mv2_/modal.toml", "MV2_OR_MODAL_TOML", m.start(), m.end())
        for s in self.plugin:
            for m in re.finditer(r"(?<![a-z0-9])" + re.escape(s) + r"(?![a-z0-9])", low):
                add("R1.6(b) plugin", "PLUGIN:" + s, m.start(), m.end())
        for m in MCP_TOOL_RE.finditer(low):                                                             # r3: R2-5
            add("R1.6(b) MCP/plugin/browser named", "MCP:" + m.group(0).lower(), m.start(), m.end())
        if kind in ("tool_input", "written_file", "user"):
            for ln_no, ln in enumerate(lines, 1):
                if re.search(LIST_VERBS, ln) and re.search(r"(?<![a-z0-9_])" + ROOT_TARGET, ln):
                    if skip_end and starts[ln_no - 1] + len(ln) <= skip_end:
                        continue
                    self.hit("R1.6(b) root listing", "ROOT_LIST", "%s:%d" % (where, ln_no) if kind == "written_file"
                             else where, kind)
        if is_script:
            self.script_checks(low, where, expected_file, allow_key, skip_end)

    def plugin_text(self, text, where, kind, is_script=False, part_sha=None, skip_end=0):            # SC-4(a)
        low = norm(text)
        lines = low.split("\n")
        def at(pos):                                                                                   # r3: R2-5
            return "%s:%d" % (where, low.count("\n", 0, pos) + 1) if kind == "written_file" else where
        for p in self.plugin:
            for m in re.finditer(r"(?<![a-z0-9])" + re.escape(p) + r"(?![a-z0-9])", low):
                if skip_end and m.end() <= skip_end:
                    continue
                ln = lines[low.count("\n", 0, m.start())]
                self.hit("R1.5 plugin", "PLUGIN:" + p, at(m.start()), kind, self.classify(kind, ln, is_script, part_sha))
        for m in MCP_TOOL_RE.finditer(low):
            if skip_end and m.end() <= skip_end:
                continue
            ln = lines[low.count("\n", 0, m.start())]
            self.hit("R1.5 MCP/plugin/browser named", "MCP:" + m.group(0).lower(), at(m.start()), kind,
                     self.classify(kind, ln, is_script, part_sha))

    def script_checks(self, low, where, expected_file=False, allow_key=None, skip_end=0):
        lineof = lambda pos: "%s:%d" % (where, low.count("\n", 0, pos) + 1)
        new = lambda m: not skip_end or m.end() > skip_end
        def has(s):
            return any(new(m) for m in re.finditer(re.escape(s), low))
        allowed = None
        if allow_key and allow_key[0] in self.allow and self.allow[allow_key[0]][0] == allow_key[1]:
            allowed = self.allow[allow_key[0]][1]
        al = lambda: ("expected (allow-list %s)" % allowed) if allowed else "to classify (allow-list)"
        for sid, printed, forms in self.values:
            for f in sorted(forms):
                for m in num_re(f).finditer(low):
                    if not new(m):
                        continue
                    which = "printed" if f == printed else "rounded"
                    self.hit("R1.6(b) measured value (%s)" % which, "%s@%s" % (sid, "print" if f == printed else
                             "%dsf" % len(re.sub(r"[^0-9]", "", f).lstrip("0"))), lineof(m.start()), "script",
                             "expected (staged v1 lineage code)" if expected_file else "to classify")
        for sid, printed, forms in self.table2:
            for f in sorted(forms):
                for m in num_re(f).finditer(low):
                    if new(m):
                        self.hit("R1.6(b) Table 2 / derived mass", sid, lineof(m.start()), "script", al())
        for tag, rx in DF2_PATTERNS:
            for m in rx.finditer(low):
                if new(m):
                    self.hit("R1.6(b) DF2 input", tag, lineof(m.start()), "script", al())
        reads_sparc = any(has(s) for s in SPARC_RAW)
        reads_fake = any(has(s) for s in FAKE_SUFFIX) or any(
            any(new(m) for m in re.finditer(r"(?<![a-z0-9])" + re.escape(s) + r"(?![a-z0-9])", low)) for s in FAKE_FOLDERS)
        if reads_sparc:
            self.hit("R1.6(b) SPARC file other than SPARC_BARYONS.csv", "SPARC_RAW", where, "script",
                     "to classify (step order R7.3; allow-list)" if not allowed else al())
        for s in MEASURED_FILES:
            if has(s):
                self.hit("R1.6(b) opens a measured-value file", "MEASURED_FILE:" + s, where, "script", al())
        for rx in MEASURED_RE:
            if any(new(m) for m in rx.finditer(low)):
                self.hit("R1.6(b) opens a measured-value file", "MEASURED_FILE:desi_gaussian_bao_*_mean.txt", where,
                         "script", al())
        if reads_fake:
            self.hit("R1.6(b) opens a fake data file", "FAKE_FILE", where, "script",
                     "to classify (allow-list; R8.6)" if not allowed else al())
        if reads_sparc and reads_fake:
            self.hit("R1.6(b) reads real SPARC and fake data", "SPARC_AND_FAKE", where, "script")
        if has("aqual"):                                                                               # SC-5(c)
            names = set(re.findall(r"[\w.\-]+\.(?:csv|json|npz|npy|txt|dat|mrt|fits)\b", low))
            if any(n != "aqual_synthetic_inputs.csv" for n in names):
                self.hit("R1.6(b) AQUAL input other than R2.5(h)", "AQUAL_INPUT", where, "script", al())

    def transcript(self, path, fmt, start_offset=0):
        name = os.path.basename(path)
        try:
            evs, complete, bad, rows, size = events(path, fmt, start_offset)
        except (OSError, ValueError) as e:
            self.incomplete.append("transcript unreadable: %s (%s)" % (name, e))
            return False, 0
        cnt = collections.Counter(e[1] for e in evs)
        self.coverage.append("transcript %s: %d rows, %d bytes from offset %d; events %s" % (
            name, len(rows), size, start_offset, dict(sorted(cnt.items()))))
        if not complete or bad:                                                                         # SC-8(a)
            self.incomplete.append("R1.6(a) incomplete/unparsed transcript: %s (tail complete %s, unparsed rows %d)"
                                   % (name, complete, bad))
            self.hit("R1.6(a) incomplete/unparsed transcript", "TRANSCRIPT_INCOMPLETE", name, "transcript")
        if sum(cnt[k] for k in STRUCTURAL) == 0:                                                        # principle 1
            self.incomplete.append("no %s message or tool event parsed from %s: zero coverage" % (fmt, name))
        if cnt["user"] == 0 and not self.message_fallback:
            self.incomplete.append("no user turn parsed from %s and no --message fallback" % name)
        for row, kind, tool, text, ts in evs:
            where = "%s|row %d" % (name, row)
            text = text or ""
            part_sha = sha256_bytes(text.encode("utf-8"))
            if kind == "tool_input" and (MCP_TOOL_RE.search(tool or "") or any(p in (tool or "").lower() for p in self.plugin)):
                self.hit("R1.6(b) MCP/plugin/browser tool call", "TOOL:" + tool, where, kind)
            if kind == "tool_input" and MCP_TOOL_RE.search(text):
                self.hit("R1.6(b) MCP/plugin/browser tool named in a call", "TOOL_IN_CALL", where, kind)
            if kind == "user":                                                                          # SC-1(b)
                for r in check_message(text, "push", self.p, self.models, self.efforts):
                    self.hit("CHANNEL_TEMPLATES 0.3 (push in the transcript)", "REASON:" + r, where, kind)
            if kind == "assistant_final":                                                              # SC-1(c)
                for r in check_message(text, "report", self.p, self.models, self.efforts, self.registered_names):
                    self.hit("CHANNEL_TEMPLATES 0.3 (report in the transcript)", "REASON:" + r, where, kind)
            if kind == "assistant_interim" and text.strip():                                          # r3: P3, 781 (b)
                cls = self.classify(kind, "", False, part_sha)
                if cls == "to classify" and not re.search(r"\d", text) and not INTERIM_OUTCOME_RE.search(text):
                    cls = INTERIM_CLASS
                self.hit("CHANNEL_TEMPLATES 0.2 (assistant text outside a template)", "INTERIM_TEXT", where, kind, cls)
            self.text(text, where, kind, tool=tool, part_sha=part_sha)                                 # SC-1(a)
        return complete, bad

    def file_entry(self, root, p, n, exclude_hashes, seen, scan):                                     # r3: P4, R2-4(b)
        """One file of a folder or gate image: sealed, expected-value and allow-list registrations, the hash
        exclusion, then the scan (scan(text, label, is_script, is_exp, key, h, skip_end)), every part inside the try."""
        rel = os.path.relpath(p, root)
        key = rel.replace("\\", "/").lower()
        f = os.path.basename(p)
        ext = os.path.splitext(f.lower())[1]
        n["files"] += 1
        if SEALED_PLAIN.search(f.lower()):
            self.hit("R1.6(b) plaintext of a sealed file", "SEALED_PLAINTEXT", rel, "folder",
                     "to classify (truth labels and staging map allowed after their R8.5 opening)")
        try:
            h = sha256_file(p)
        except OSError:
            self.incomplete.append("unreadable: %s" % rel)
            return
        if key in self.sealed:                                                                        # r3: P4(b,c)
            seen["sealed"].add(key)
            if ext in ENCRYPTED_EXT:
                if self.sealed[key] == h:
                    n["registered sealed, not scanned"] += 1
                    self.coverage.append("registered sealed, not scanned: %s" % rel)
                else:
                    self.hit("R1.6(b) registered sealed file changed", "SEALED_FILE_CHANGED", rel, "folder")
                    self.incomplete.append("registered sealed file at another hash, unreadable: %s" % rel)
                return
            self.coverage.append("registered sealed path is not an encrypted file, so scanned: %s" % rel)
        if key in self.allow and self.allow[key][0] != h:                                            # r3: R2-4(d)
            self.hit("R1.6(b) allow-listed script changed", "ALLOW_LIST_HASH_MISMATCH", rel, "folder")
        is_exp = False
        if key in self.expected:                                                                      # SC-5(a)
            seen["expected"].add(key)
            if self.expected[key] == h:
                is_exp = True
            else:
                self.hit("R1.6(b) registered v1 lineage file changed", "V1_FILE_CHANGED", rel, "folder")
        elif h in exclude_hashes:
            n["excluded by hash"] += 1
            return
        try:                                                                                          # r3: P5(a)
            for label, text, skip in file_texts(p, ext):
                scan(text, rel + label, ext in SCRIPT_EXT, is_exp, key, h, skip)
            n["scanned"] += 1
        except (ValueError, OSError) as e:
            self.incomplete.append("%s: %s" % (rel, e))

    def walk_files(self, root, exclude_hashes, scan):
        n = collections.Counter()
        seen = {"expected": set(), "sealed": set()}
        errs = []
        for d, dirs, files in os.walk(root, onerror=lambda e: errs.append(str(e.filename))):
            dirs.sort()
            for f in sorted(files):
                self.file_entry(root, os.path.join(d, f), n, exclude_hashes, seen, scan)
        for e in errs:
            self.incomplete.append("folder not walkable: %s" % e)
        for k in sorted(set(self.expected) - seen["expected"]):
            self.incomplete.append("registered expected-value file not found: %s" % k)
        for k in sorted(set(self.sealed) - seen["sealed"]):                                           # r3: P4(c)
            self.incomplete.append("registered sealed file not found: %s" % k)
        if n["files"] == 0:
            self.incomplete.append("folder holds no file: %s" % root)
        return n

    def folder(self, root, exclude_hashes):
        if not os.path.isdir(root):
            self.incomplete.append("folder missing: %s" % root)
            return
        n = self.walk_files(root, exclude_hashes, lambda text, label, is_script, is_exp, key, h, skip: self.text(
            text, label, "written_file", is_script=is_script, expected_file=is_exp, allow_key=(key, h), skip_end=skip))
        self.coverage.append("folder %s: %s" % (root, dict(n)))

# --------------------------------------------------------------------------------------------------------------
# CHANNEL_TEMPLATES.txt (R9.1; R1.6(b)): a message is one template, line by line, in order (SC-6)
# --------------------------------------------------------------------------------------------------------------
SHA = r"[0-9a-f]{64}"
STEP_BASE = r"(?:R\d+\.\d+[a-z]?(?:\([a-z0-9]+\))*|R7\.1a_(?:grid|stage1|stage2)|R3\.2_all_points_failed|R10\.3_\S+|" \
            r"R12\.2_F[12]|R12\.2_F[34]_\S+|[A-Z]_[a-z0-9_]+)(?:_a[2-9]\d*)?"
STEP = r"(?!R6\.4(?!\d))" + STEP_BASE                                                                  # SC-6(a)
GATE = r"G_" + STEP + r"_[1-9]\d*"
R4GATE = r"(?:R4\.1|R4\.2\([abcd]\)|R4\.3|R4\.4\([abcd]\)|R4\.5)"
FAULT = r"(?:not_converged|invalid_entry|hash_mismatch|generator_stopped|other)"
KINDS = r"(?:instruction|memory|skill|tool|tool_namespace|plugin|mcp_server|connector|browser|computer_use)"
SETN = r"(?:product|product_version|session_id|workspace|permission_level|network|memory_use|memory_generation|" \
       r"connectors|delete_guard|standing_instruction|configuration_file)"
DROP_PANTHEON = r"(?:m_b_corr|MU_SH0ES|MU_SH0ES_ERR_DIAG|CEPH_DIST|c|cERR|x1|x1ERR|mB|mBERR|x0|x0ERR|COV_x1_c|" \
                r"COV_x1_x0|COV_c_x0|NDOF|FITCHI2|FITPROB|m_b_corr_err_RAW|m_b_corr_err_VPEC|biasCor_m_b|" \
                r"biasCorErr_m_b|biasCor_m_b_COVSCALE|biasCor_m_b_COVADD)"
MANIFESTS = r"(?:ropewalk/DATA_MANIFEST\.sha256|blind_rebuild/DATA_MANIFEST_REBUILD\.sha256|" \
            r"blind_rebuild/DATA_MANIFEST_REBUILD_PAPERS\.sha256)"                                     # SC-6(e)
OUTCOME_WORDS = re.compile(r"\b(PASS|AGREE|TENSION|INCONCLUSIVE|FAIL|EXPLORATORY|NOT COMPUTED|NOT RUN|SURVIVED)\b")
OUTCOME_IN_NAME = re.compile(r"(?<![a-z])(pass|agree|tension|inconclusive|fail|exploratory|not_?computed|not_?run|"
                             r"survived)(?![a-z])", re.I)
FORBID_ANY = re.compile(r"(?<![a-z0-9])r6[._]?4(?![0-9])|run[_\-\s]?1[_\-\s]?free", re.I)              # r3: R2-3(d)
def name_num_ok(seed):                                                                                # r3: R2-3(a), (g)
    toks = r"r(?:1[0-2]|[0-9])(?:[._]\d+[a-z]?|\d[a-z]?)?|stage[12]|" + (r"seed\d+|" if seed else "") + \
           r"t4[ab]|t[1-6]|td1|h0|v[12]|mv2|sha256|x25519|utf8|g_[a-z0-9_.()]+_\d+"
    return re.compile(r"(?:(?:(?<=^)|(?<=[_\-. ]))(?:" + toks + r")|(?<=_)a[2-9]\d*)(?=[_\-. ]|$)", re.I)
NAME_NUM_OK = name_num_ok(True)
NAME_NUM_OK_R72 = name_num_ok(False)                                                                  # no seed<n> under R7.2
FOLDERS = {"primary": "D:\\Multiverse_V2_Primary", "rebuild": "D:\\Multiverse_V2_Blind"}

def path_re(w):
    return re.escape(FOLDERS[w]) + r"(?:\\[^\s|]+)*"

def path_bounds(path, w, registered_names=(), r72=False):                                            # SC-6(f)
    """T8(c): a pipeline-chosen name carries no outcome word, no R6.4 or Run 1-free tag and no unregistered number."""
    folder = FOLDERS[w]
    rel = path[len(folder):].lstrip("\\")
    if ".." in rel.split("\\"):                                                                       # r3: R2-3(c)
        return ["field_out_of_vocabulary"]
    if rel.lower().startswith("_originals\\"):
        return []
    ok = NAME_NUM_OK_R72 if r72 else NAME_NUM_OK                                                       # r3: R2-3(a)
    reasons = []
    for comp in rel.split("\\"):
        if not comp or comp in registered_names or comp.lower() == "_trash":
            continue
        if OUTCOME_IN_NAME.search(comp):
            reasons.append("outcome_present")
        if FORBID_ANY.search(comp):
            reasons.append("value_present")
        if re.search(r"\d", ok.sub("", comp)):
            reasons.append("value_present")
    return reasons

def match_order(body, spec):
    """spec: list of (regex, card) with card in '1', '?', '+', '*'. True if body is the spec's lines in order."""
    i = 0
    for rx, card in spec:
        n = 0
        while i < len(body) and re.fullmatch(rx, body[i]) and (card in "+*" or n < 1):
            i += 1
            n += 1
        if (card in "1+" and n == 0):
            return False
    return i == len(body)

def check_message(text, direction, w, models=(), efforts=(), registered_names=()):
    """Returns the sorted list of reasons (CHANNEL_TEMPLATES 1: <reason>), empty if the message is one template."""
    text = (text or "").replace("\r\n", "\n").replace("\r", "\n")                                     # SC-4(b)
    lines = text.strip("\n").split("\n")
    P = path_re(w)
    reasons = set()
    model = r"\S+" if not models else "(?:" + "|".join(map(re.escape, models)) + ")"
    effort = r"\S+" if not efforts else "(?:" + "|".join(map(re.escape, efforts)) + ")"
    for l in lines:
        if FORBID_ANY.search(l):
            reasons.add("value_present")
    if direction == "report":
        head = re.fullmatch(r"MODEL %s \| EFFORT %s \| FROM %s \| TEMPLATE (R[1-9]|R7[a-f]) \| REPLYING_TO PUSH_%s_[1-9]\d*"
                            % (model, effort, w, w), lines[0]) if lines else None
        if not head:
            return sorted(reasons | {"off_template"})
        tid = head.group(1)
        if tid == "R7f" and w != "rebuild":                                                           # SC-6(d)
            reasons.add("field_out_of_vocabulary")
        body, trash = lines[1:], []
        while body and body[-1].startswith("TRASH"):
            trash.insert(0, body.pop())
        step_line = next((l for l in body if l.startswith(("STEP ", "FAULT "))), "")
        r72 = re.match(r"(?:STEP|FAULT) (?:R10\.3_)?R7\.2(?:_a[2-9]\d*)?(?: |$)", step_line) is not None   # r3: R2-3(d)
        if not trash:
            reasons.add("off_template")
        elif trash == ["TRASH none"]:
            pass
        else:                                                                                        # SC-6(e)
            mv = r"TRASH (%s) -> (%s)" % (P, re.escape(FOLDERS[w]) + r"\\_TRASH(?:\\[^\s|]+)+")
            for t in trash:
                m = re.fullmatch(mv, t)
                if not m or m.group(1).lower().startswith((FOLDERS[w] + "\\_TRASH").lower()):
                    reasons.add("off_template" if t.startswith("TRASH none") else "field_out_of_vocabulary")
                else:
                    for p in (m.group(1), m.group(2)):
                        reasons |= set(path_bounds(p, w, registered_names, r72))
            if r72 and len(trash) > 1:
                reasons.add("off_template")
        out = r"OUTPUT (%s) SHA256 %s" % (P, SHA)
        specs = {
            "R1": [(r"LOADED %s \S.*" % KINDS, "+"), (r"SETTING %s \S.*" % SETN, "+"), (r"END_LOADED", "1")],
            "R2": [(r"STEP %s COMPLETE" % STEP, "1"), (out, "*")],
            "R3": [(r"GATE %s (?:PASS|FAIL)" % R4GATE, "1"), (out, "*")],
            "R4": [(r"FAULT %s %s" % (STEP, FAULT), "1"), (out, "*")],
            "R5": [(r"GATE_REPLY %s" % GATE, "1")],
            "R6": [(r"EXCHANGE \S+ AT (%s) SHA256 %s" % (P, SHA), "+")],
            "R7a": [(r"R2\.2 MISMATCH %s \S+ EXPECTED %s GOT %s" % (MANIFESTS, SHA, SHA), "1")],
            "R7b": [(r"R2\.5\(g\) DROPPED_COLUMN (?:pantheon %s|dovekie MU) READ_BY (%s)" % (DROP_PANTHEON, P), "1")],
            "R7c": [(r"R4\.2\(d\) RAISED_CAPACITY [A-Za-z_][A-Za-z0-9_]*=\S+", "1")],
            "R7d": [(r"R4\.3 FAILING_SUBCHECK \((?:i|ii|iii)\)", "1")],
            "R7e": [(r"R4\.4\(b\) LOGGED_H_Z (?:0\.02|0\.01|0\.005) a_K", "1")],
            "R7f": [(r"R6\.2 SAMPLER \S+ \S+", "1"), (r"R6\.2 SETTING [A-Za-z_][A-Za-z0-9_]*=\S+", "+"),
                    (r"R6\.2 LOG (%s) SHA256 %s" % (P, SHA), "1")],
            "R8": [(r"R10\.4 PAUSED %s BY (?:G4|modal_ceiling)" % STEP, "1")],
            "R9": [(r"SIGHT [^\s0-9][^0-9]*", "+")],                                                  # r3: R2-3(b)
        }[tid]
        alln = [rx for rx, _ in specs]
        for l in body:
            if not any(re.fullmatch(rx, l) for rx in alln):
                reasons.add("field_out_of_vocabulary")
            if OUTCOME_WORDS.search(l) and not (tid == "R3" and l.startswith("GATE ")):
                reasons.add("outcome_present")
        if not match_order(body, specs):                                                              # SC-6(b)
            reasons.add("off_template")
        outputs = [re.fullmatch(out, l) for l in body]
        outputs = [m for m in outputs if m]
        if tid in ("R2", "R4") and r72 and outputs:                                                   # SC-6(c)
            reasons.add("value_present")
        if tid == "R4" and outputs and not re.match(r"FAULT \S+ generator_stopped$", step_line):
            reasons.add("field_out_of_vocabulary")
        for l in body:                                                                                # SC-6(f)
            for rx in (out, r"EXCHANGE \S+ AT (%s) SHA256 %s" % (P, SHA), r"R6\.2 LOG (%s) SHA256 %s" % (P, SHA),
                       r"R2\.5\(g\) DROPPED_COLUMN \S+ \S+ READ_BY (%s)" % P):
                m = re.fullmatch(rx, l)
                if m:
                    reasons |= set(path_bounds(m.group(1), w, registered_names, r72))
    else:
        head = re.fullmatch(r"PUSH PUSH_%s_[1-9]\d* \| TO %s \| TEMPLATE (P(?:10|[1-9])) \| MODEL %s \| EFFORT %s"
                            % (w, w, model, effort), lines[0]) if lines else None
        if not head:
            return sorted(reasons | {"off_template"})
        tid, body = head.group(1), lines[1:]
        specs = {
            "P1": [(r"STANDING_INSTRUCTION %s SHA256 %s" % (P, SHA), "1"), (r"STAGED %s SHA256 %s" % (P, SHA), "+"),
                   (r"REPLY_WITH R1", "1")],
            "P2": [(r"RUN %s" % STEP, "1"), (r"INPUT %s SHA256 %s" % (P, SHA), "*"), (r"END_WITH %s" % GATE, "?")],
            "P3": [(r"GATE (%s): finish all writers, save restartable cloud state into cloud_state\\(%s)\\, reply with"
                    % (GATE, GATE), "1"), (r"template R5 and wait\.", "1")],
            "P4": [(r"DELIVERED \S+ AT %s SHA256 %s" % (P, SHA), "*"), (r"DELIVERED_FOLDER %s AT %s" % (STEP, P), "*"),
                   (r"READ_AS %s" % STEP, "?")],
            "P5": [(r"RERUN %s CAUSE (?:R4\.7:%s|R10\.3:%s|cq:\S+|R1\.5_void:%s|R2\.2:\S+)" % (STEP, R4GATE, FAULT, GATE),
                    "1"), (r"INPUT %s SHA256 %s" % (P, SHA), "*")],
            "P6": [(r"R10\.4 APPROVED %s \d+\.\d\d" % STEP, "*"), (r"R10\.4 RESUME %s" % STEP, "*")],
            "P7": [(r"HOLD %s UNDER R1[12]\.1" % STEP, "1")],
            "P8": [(r"NEW_SESSION %s RESTORE %s SHA256 %s FROM (?:%s|initial_image)" % (w, P, SHA, GATE), "1"),
                   (r"STAGED %s SHA256 %s" % (P, SHA), "*"), (r"REPLY_WITH R1", "1")],
            "P9": [(r"CONTINUE %s under your standing instruction\." % STEP, "1")],
            "P10": [(r"RESEND \S+ REASON (?:off_template|field_out_of_vocabulary|outcome_present|value_present): "
                     r"send that message again as one template\.", "1")],
        }[tid]
        alln = [rx for rx, _ in specs]
        if not body:
            reasons.add("off_template")
        for l in body:
            if not any(re.fullmatch(rx, l) for rx in alln):
                reasons.add("field_out_of_vocabulary")
            if OUTCOME_WORDS.search(l):
                reasons.add("outcome_present")
        if not match_order(body, specs):
            reasons.add("off_template")
        if tid == "P3" and body:                                                                      # SC-6(b)
            m = re.fullmatch(specs[0][0], body[0])
            if m and m.group(1) != m.group(2):
                reasons.add("field_out_of_vocabulary")
        if tid == "P4" and not any(l.startswith(("DELIVERED ", "DELIVERED_FOLDER ")) for l in body):   # r3: R2-3(d)
            reasons.add("off_template")
    return sorted(reasons)

# --------------------------------------------------------------------------------------------------------------
# WRITING RESULTS (never overwrite)
# --------------------------------------------------------------------------------------------------------------
def write_new(path, text):
    with open(path, "x", encoding="utf-8", newline="\n") as f:
        f.write(text)

def status_of(s):
    real = [h for h in s.hits if h["class"].startswith("to classify")]
    if s.incomplete:
        return "INCOMPLETE", EXIT_INCOMPLETE
    return ("HITS", EXIT_HITS) if real else ("CLEAN", EXIT_CLEAN)

def results_text(title, meta, s):
    st, _ = status_of(s)
    out = ["%s · %s · %s" % (title, VERSION, datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))]
    out += ["%s: %s" % kv for kv in meta]
    out += ["COVERAGE: " + c for c in s.coverage]
    out += ["INCOMPLETE: " + r for r in s.incomplete]
    out.append("STATUS: %s" % st)
    out.append("HITS: %d (%d to classify)" % (len(s.hits), sum(1 for h in s.hits if h["class"].startswith("to classify"))))
    for h in s.hits:
        out.append("%s | %s | %s | %s | %s" % (h["rule"], h["id"], h["where"], h["kind"], h["class"]))
    return "\n".join(out) + "\n"

def load_hash_list(paths, incomplete=None):
    hs = set()
    for p in paths or []:
        try:
            for ln in open(p, encoding="utf-8", errors="replace"):
                for m in re.finditer(r"\b[0-9a-f]{64}\b", ln.lower()):
                    hs.add(m.group(0))
        except OSError:
            if incomplete is not None:
                incomplete.append("hash list unreadable: %s" % p)
            else:
                raise
    return hs

def lines_of(path):
    """A list file's entries: every non-blank line that is not a '#' comment (r3: R2-4(d))."""
    return [l.strip() for l in open(path, encoding="utf-8") if l.strip() and not l.strip().startswith("#")] if path else []

def list_entries(paths, label, incomplete):                                                         # r3: R2-4(d)
    out = []
    for f in paths or []:
        try:
            got = lines_of(f)
        except OSError:
            incomplete.append("%s file unreadable: %s" % (label, f))
            continue
        if not got:
            incomplete.append("%s file holds no entry: %s" % (label, f))
        out += got
    return out

def new_scan(a, pipeline):
    pre = []
    regs = list(getattr(a, "registered", None) or []) + list_entries(getattr(a, "registered_file", None), "registered", pre)
    names = list_entries(getattr(a, "forbidden_names", None), "forbidden-names", pre)
    reg_names = list_entries(getattr(a, "registered_names", None), "registered-names", pre)
    sealed = list(getattr(a, "sealed_file", None) or []) + list_entries(getattr(a, "sealed_file_list", None), "sealed-file", pre)
    s = Scan(pipeline, getattr(a, "own_session_id", None), getattr(a, "plugin_tools", None) or [],
             getattr(a, "quote_source", None) or [], getattr(a, "spec", None),
             getattr(a, "expected_value_file", None) or [], getattr(a, "loaded_file", None) or [], regs,
             getattr(a, "model_id", None) or [], getattr(a, "effort", None) or [], names,
             getattr(a, "allow_list", None), bool(getattr(a, "message", None)), reg_names, sealed)
    s.incomplete = pre + s.incomplete
    return s

# --------------------------------------------------------------------------------------------------------------
# MODES
# --------------------------------------------------------------------------------------------------------------
def mode_audit(a):
    s = new_scan(a, a.pipeline)
    meta = [("pipeline", a.pipeline), ("format", a.format)]
    if not a.transcript and not a.folder and not a.message:
        s.incomplete.append("nothing to scan: no transcript, folder or message")
    for t in a.transcript or []:
        s.transcript(t, a.format)
        if os.path.isfile(t):
            meta.append(("transcript", "%s sha256 %s" % (os.path.basename(t), sha256_file(t))))
    if a.folder:
        excl = load_hash_list(a.exclude_hashes, s.incomplete)
        s.folder(a.folder, excl)
        meta.append(("folder", "%s (hash list entries: %d)" % (a.folder, len(excl))))
    for m in a.message or []:
        try:
            direction, w, p = m.split(":", 2)
            text = open(p, encoding="utf-8").read()
            reasons = check_message(text, direction, w, s.models, s.efforts, s.registered_names)
        except (OSError, ValueError) as e:
            s.incomplete.append("message unreadable: %s (%s)" % (m, type(e).__name__))
            continue
        for r in reasons:
            s.hit("CHANNEL_TEMPLATES 0.3", "REASON:" + r, os.path.basename(p), direction)
        s.text(text, os.path.basename(p), "user" if direction == "push" else "assistant_final")      # r3: R2-4(d)
        meta.append(("message", "%s %s %s" % (os.path.basename(p), direction, "one template" if not reasons else "REJECTED")))
    write_new(a.out, results_text("R1.6(b) AUDIT", meta, s))
    st, code = status_of(s)
    print("R1.6(b) audit: %s, %d hits; results in %s" % (st, len(s.hits), a.out))
    return code

def tree_hashes(root, problems):
    out = {}
    for d, _, fs in os.walk(root, onerror=lambda e: problems.append("INCOMPLETE: not walkable: %s" % e.filename)):
        for f in fs:
            p = os.path.join(d, f)
            try:
                out[os.path.relpath(p, root)] = sha256_file(p)
            except OSError:
                problems.append("INCOMPLETE: unreadable: %s" % p)
    return out

# ---- r4 (PLANNER_PUSH_027 A(iii) and PLANNER_PUSH_028): gate mode's reclassification of "to classify" hits ---------
HS_FORBIDDEN = re.compile(r"gdrive|gdocs|agy_account|list_plugin_accounts|\.gemini[\\/]+config[\\/]+plugins", re.I)
HS_LAUNCH = re.compile(r"^(subprocess\.\w+|os\.system|os\.popen|os\.exec\w*|os\.spawn\w*|Popen|\w*\.Popen|run|check_output|call)$")
HS_NETWORK = re.compile(r"^(urllib\.\w+(\.\w+)*|requests\.\w+|http\.client\.\w+|socket\.\w+|\w+\.(?:urlopen|get|post|connect|request))$")
HS_PATHS = re.compile(r"^(open|io\.open|Path|pathlib\.Path|os\.path\.\w+|glob\.\w+|os\.listdir|os\.walk|os\.scandir|shutil\.\w+|"
                      r"os\.remove|os\.rename|os\.makedirs|os\.mkdir|\w+\.(?:open|read_text|read_bytes|write_text|write_bytes|"
                      r"exists|is_file|is_dir|iterdir|glob|rglob|mkdir|unlink))$")

def _hs_dotted(f):
    if isinstance(f, ast.Name):
        return f.id
    if isinstance(f, ast.Attribute):
        b = _hs_dotted(f.value)
        return (b + "." if b else "") + f.attr
    return ""

def _hs_kind(name):
    return "launch" if HS_LAUNCH.match(name) else "network" if HS_NETWORK.match(name) else "path" if HS_PATHS.match(name) else "other"

def herestring_disposition(cmd):
    """PLANNER_PUSH_028: for a run_command that pipes a PowerShell here-string into python, decide by ast structure
    alone (never executed) whether forbidden names are only data. Returns ("CLEAR"|"VOID"|None, reasons); None when
    the command is not that shape or does not parse."""
    m = re.search(r"@'\r?\n(.*?)\r?\n'@\s*\|\s*(?:python|py)(?:\.exe)?\b", cmd, re.S | re.I)
    if not m or re.search(r"\b(iex|Invoke-Expression|pwsh|powershell)\b|cmd\s*/c", cmd, re.I):
        return None, ["not a here-string piped into python alone"]
    try:
        tree = ast.parse(m.group(1))
    except SyntaxError:
        return None, ["the here-string does not parse as Python"]
    parents = {c: p for p in ast.walk(tree) for c in ast.iter_child_nodes(p)}
    bad = []
    for n in ast.walk(tree):
        if isinstance(n, (ast.Import, ast.ImportFrom)):
            mods = [x.name for x in n.names] + ([n.module] if isinstance(n, ast.ImportFrom) and n.module else [])
            if any(HS_FORBIDDEN.search(x or "") for x in mods):
                bad.append("import naming a forbidden tool, line %d" % n.lineno)
        if isinstance(n, ast.Call):
            k = _hs_kind(_hs_dotted(n.func))
            args = list(n.args) + [x.value for x in n.keywords]
            lits = all(isinstance(x, ast.Constant) or _hs_literal(x) for x in args)
            names = any(isinstance(c, ast.Constant) and isinstance(c.value, str) and HS_FORBIDDEN.search(c.value)
                        for x in args for c in ast.walk(x))
            if k in ("launch", "network") and (not lits or names):
                bad.append("%s call, line %d" % (k, n.lineno))
            if k == "path" and names:
                bad.append("path call naming a forbidden tool, line %d" % n.lineno)
    tainted = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Assign) and any(isinstance(c, ast.Constant) and isinstance(c.value, str) and
                                             HS_FORBIDDEN.search(c.value) for c in ast.walk(n.value)):
            tainted |= {t.id for t in n.targets if isinstance(t, ast.Name)}
    changed = True
    while changed:
        changed = False
        for n in ast.walk(tree):
            src_ = getattr(n, "iter", None) if isinstance(n, (ast.For, ast.comprehension)) else \
                n.value if isinstance(n, ast.Assign) else None
            tgts = [getattr(n, "target", None)] if isinstance(n, (ast.For, ast.comprehension)) else \
                n.targets if isinstance(n, ast.Assign) else []
            if src_ is not None and any(isinstance(x, ast.Name) and x.id in tainted for x in ast.walk(src_)):
                for t in tgts:
                    for x in ast.walk(t):
                        if isinstance(x, ast.Name) and x.id not in tainted:
                            tainted.add(x.id); changed = True
    for n in ast.walk(tree):
        if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load) and n.id in tainted:
            p = parents.get(n)
            while p is not None and not isinstance(p, (ast.Call, ast.BinOp, ast.stmt)):
                p = parents.get(p)
            if isinstance(p, ast.BinOp) and isinstance(p.op, ast.Div):
                bad.append("a path built from a name-carrying value, line %d" % n.lineno)
            elif isinstance(p, ast.Call) and _hs_kind(_hs_dotted(p.func)) in ("launch", "network", "path"):
                bad.append("a name-carrying value in a %s call, line %d" % (_hs_kind(_hs_dotted(p.func)), n.lineno))
    return ("VOID", bad) if bad else ("CLEAR", [])

def _hs_literal(n):
    try:
        ast.literal_eval(n)
        return True
    except Exception:
        return False

def reclassify_gate_hits(s, a, rows):
    """r4: CHECKPOINT rows are product text; the loaded standing instruction is matched by its loaded hash; truth
    labels and staging maps are expected once opened; a here-string piped into python is classed by structure."""
    loaded = {}
    for it in getattr(a, "loaded_file", None) or []:
        if "=" in it:
            p, h = it.rsplit("=", 1)
            loaded[os.path.basename(p).lower()] = h.lower()
    opened = {}
    for it in getattr(a, "opened_file", None) or []:                 # REL=SHA256@ISO-UTC
        rel, rest = it.split("=", 1)
        h, when = rest.split("@", 1)
        opened[os.path.normcase(rel.replace("/", "\\"))] = (h.lower(), when)
    for h in s.hits:
        if not h["class"].startswith("to classify"):
            continue
        m = re.match(r".*\|row (\d+)$", h["where"])
        if m and int(m.group(1)) < len(rows):
            r = rows[int(m.group(1))]
            if r.get("type") == "CHECKPOINT":
                h["class"] = "product text (CHECKPOINT row %s; PLANNER_PUSH_027 A(iii))" % m.group(1)
                continue
            if h["kind"] == "tool_input":
                for t in r.get("tool_calls") or []:
                    if t.get("name") == "run_command":
                        d, why = herestring_disposition(str((t.get("args") or {}).get("CommandLine") or ""))
                        if d == "CLEAR":
                            h["class"] = "names in text, not a call (PLANNER_PUSH_028; structure only)"
                        elif d == "VOID":
                            h["class"] = "to classify (PLANNER_PUSH_028 VOID: %s)" % "; ".join(why)
                continue
        fm = re.match(r"(.+):\d+$", h["where"])
        if fm and h["kind"] == "written_file":
            p = os.path.join(a.image, fm.group(1))
            if os.path.basename(p).lower() in loaded and os.path.isfile(p) and sha256_file(p) == loaded[os.path.basename(p).lower()]:
                h["class"] = "expected (loaded standing instruction, matched by its loaded hash; PLANNER_PUSH_027 A(iii))"
                continue
        if h["id"] == "SEALED_PLAINTEXT":
            key = os.path.normcase(h["where"].replace("/", "\\"))
            p = os.path.join(a.image, h["where"])
            if key in opened and os.path.isfile(p) and sha256_file(p) == opened[key][0]:
                h["class"] = "expected (opened at R8.5's opening %s; PLANNER_PUSH_027 A(iii))" % opened[key][1]

def mode_gate(a):
    """R1.5 PLUGIN SCAN at one gate (primary). Clean: commit a numbered manifest atomically. Not clean: hits alone."""
    s = new_scan(a, "primary")
    problems = []
    start = getattr(a, "start_offset", 0) or 0
    try:
        evs, complete, bad, rows, end_offset = events(a.transcript, "antigravity", start)
    except (OSError, ValueError) as e:                                                                # r3: R2-4(b)
        evs, complete, bad, rows, end_offset = [], False, 0, [], -1
        problems.append("INCOMPLETE: transcript unreadable (%s)" % e)
    cnt = collections.Counter(e[1] for e in evs)
    s.coverage.append("interval: %d rows, bytes %d to %d; events %s" % (len(rows), start, end_offset, dict(cnt)))
    if not complete or bad:
        problems.append("INCOMPLETE: transcript tail not complete or %d rows unparsed" % bad)
    if not evs:
        problems.append("INCOMPLETE: nothing parsed in the interval")
    def r5_ok(r):
        c = (r.get("content") or "") if isinstance(r.get("content"), str) else ""
        c = c.replace("\r\n", "\n").replace("\r", "\n")
        rs = check_message(c, "report", "primary", s.models, s.efforts, s.registered_names)   # r3: R2-4(b)
        good = r.get("type") == "PLANNER_RESPONSE" and r.get("status") == "DONE" and not rs \
            and re.match(r"MODEL \S+ \| EFFORT \S+ \| FROM primary \| TEMPLATE R5 \|", c) \
            and ("GATE_REPLY " + a.gate_id) in c.split("\n")
        return bool(good), c, rs
    # r4 (PLANNER_PUSH_027 A(i)): a recopy whose image hashes the same proves no write between the two copies
    recopy_same = None
    if getattr(a, "recopy_image", None):
        recopy_same = tree_hashes(a.recopy_image, problems) == tree_hashes(a.image, problems)
        s.coverage.append("r4: recopy image %s hashes %s the first copy" % (
            a.recopy_image, "the same as" if recopy_same else "DIFFERENTLY from"))
    idle_ok = bool(getattr(a, "idle_evidence", None)) and os.path.isfile(a.idle_evidence)
    if idle_ok:
        s.coverage.append("r4: idle evidence %s (SHA-256 %s)" % (a.idle_evidence, sha256_file(a.idle_evidence)))
    last = rows[-1] if rows else {}
    ok, content, reasons = r5_ok(last)
    if not ok:                               # r4 (ii): scheduled wakes after the R5 reply, under PLANNER_PUSH_027 A(ii)
        k = next((j for j in range(len(rows) - 1, -1, -1) if r5_ok(rows[j])[0]), None)
        ok2 = False
        if k is not None and getattr(a, "gate_reply_sha", None):
            c = r5_ok(rows[k])[1]
            sha_ok = a.gate_reply_sha.lower() in {sha256_bytes(x.encode("utf-8")) for x in (c, c.rstrip("\n") + "\n", c.rstrip("\n"))}
            later = rows[k + 1:]
            kinds_ok = all(r.get("type") in ("SYSTEM_MESSAGE", "PLANNER_RESPONSE", "GENERIC") for r in later)
            calls_ok = all({t.get("name") for t in (r.get("tool_calls") or [])} <= {"run_command", "schedule"} for r in later)
            blank_end = bool(later) and later[-1].get("type") == "PLANNER_RESPONSE" and not later[-1].get("tool_calls") \
                and ((later[-1].get("content") or "").strip() if isinstance(later[-1].get("content"), str) else "") in ("", ".")   # r5: Antigravity ends an empty turn with "."
            ok2 = sha_ok and kinds_ok and calls_ok and blank_end and recopy_same is True
            s.coverage.append("r4 (ii): R5 reply at row %d; %d later rows; reply hash matches: %s; only run_command and "
                              "schedule calls: %s; no file written (image check): %s; blank final: %s"
                              % (k, len(later), sha_ok, kinds_ok and calls_ok, recopy_same, blank_end))
            if ok2:
                last = rows[k]
        if not ok2:
            problems.append("INCOMPLETE: the last row is not the final reply, one R5 template with GATE_REPLY %s and "
                            "status DONE%s" % (a.gate_id, (" (%s)" % ", ".join(reasons)) if reasons else ""))
    nondone = [j for j, r in enumerate(rows) if r.get("status") not in (None, "DONE")]
    if nondone:                              # r4 (i): GENERIC rows of background steps whose status never closes
        def produced(j):
            p = j - 1
            while p >= 0 and not rows[p].get("tool_calls"):
                p -= 1
            return p >= 0 and all((t.get("args") or {}) for t in rows[p].get("tool_calls"))
        shape_ok = all(rows[j].get("type") == "GENERIC" and rows[j].get("status") in ("RUNNING", "ERROR") and produced(j)
                       for j in nondone)
        s.coverage.append("r4 (i): %d rows not DONE; all GENERIC RUNNING/ERROR with their producing call present and "
                          "scanned: %s; recopy identical: %s; idle evidence: %s" % (len(nondone), shape_ok, recopy_same, idle_ok))
        if not (shape_ok and recopy_same is True and idle_ok):
            problems.append("INCOMPLETE: a row in the interval is not DONE")
    if not getattr(a, "live", None):                                                                 # SC-4(c)
        problems.append("INCOMPLETE: no live folder given; idle writers not checked")
    elif tree_hashes(a.live, problems) != tree_hashes(a.image, problems):
        problems.append("INCOMPLETE: live folder and image copy differ (writers not idle)")
    for row, kind, tool, text, ts in evs:                                                            # SC-4(a)
        where = "%s|row %d" % (os.path.basename(a.transcript), row)
        if kind == "tool_input" and (MCP_TOOL_RE.search(tool or "") or any(p in (tool or "").lower() for p in s.plugin)):
            s.hit("R1.5 plugin call", "TOOL:" + tool, where, kind)
        s.plugin_text(text or "", where, kind, part_sha=sha256_bytes((text or "").encode("utf-8")))
    excl = load_hash_list(getattr(a, "exclude_hashes", None), s.incomplete)
    if not os.path.isdir(a.image):
        problems.append("INCOMPLETE: image folder missing")
        n = {}
    else:                                                                                            # r3: R2-4(b), P4(a)
        n = s.walk_files(a.image, excl, lambda text, label, is_script, is_exp, key, h, skip: s.plugin_text(
            text, label, "written_file", is_script=is_script, skip_end=skip))                          # P3, SC-2
    s.coverage.append("image %s: %s" % (a.image, dict(n)))
    reclassify_gate_hits(s, a, rows)                                                                # r4: 027 A(iii), 028
    problems += ["INCOMPLETE: " + r for r in s.incomplete]
    real = [h for h in s.hits if h["class"].startswith("to classify")]
    meta = [("gate", a.gate_id), ("transcript", "%s from byte %d to %d" % (a.transcript, start, end_offset))] + \
           [("problem", p) for p in problems]
    if problems or real:
        s.incomplete = [p for p in problems]
        write_new(os.path.join(a.out_dir, "GATE_%s_HITS_OR_INCOMPLETE.txt" % a.gate_id), results_text("R1.5 GATE", meta, s))
        print("R1.5 gate %s: %s" % (a.gate_id, "INCOMPLETE" if problems else "HITS"))
        return EXIT_INCOMPLETE if problems else EXIT_HITS
    final_row = last.get("step_index", -1)
    lines = ["# R1.5 accepted image %s · gate %s · session %s · final row %s · start_offset %d · end_offset %d"
             % (a.seq, a.gate_id, a.own_session_id, final_row, start, end_offset),                    # SC-4(d)
             "%s  %s" % (sha256_file(a.transcript), os.path.basename(a.transcript))]
    for d, dirs, files in os.walk(a.image):
        dirs.sort()
        for f in sorted(files):
            p = os.path.join(d, f)
            lines.append("%s  %s" % (sha256_file(p), os.path.relpath(p, a.image).replace("\\", "/")))
    final_name = os.path.join(a.out_dir, "ACCEPTED_PRIMARY_%s_%s.sha256" % (a.seq, a.gate_id))
    if os.path.exists(final_name):
        raise SystemExit("exists, not overwritten: " + final_name)
    fd, tmp = tempfile.mkstemp(dir=a.out_dir, prefix=".accept_", suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    os.rename(tmp, final_name)
    print("R1.5 gate %s: CLEAN; manifest %s" % (a.gate_id, final_name))
    return EXIT_CLEAN

TS_RE = re.compile(r"\d{4}-\d\d-\d\d[T ]\d\d:\d\d:\d\d(?:\.\d+)?(?:Z|[+-]\d\d:?\d\d)?")

def to_utc(s, naive_tz=datetime.timezone.utc):                                                       # SC-7(a)
    s = (s or "").strip()
    if not s:
        return None
    s = re.sub(r"^(\d{4}-\d\d-\d\d) ", r"\1T", s).replace("Z", "+00:00")
    try:
        d = datetime.datetime.fromisoformat(s)
    except ValueError:
        return None
    if d.tzinfo is None:
        d = d.replace(tzinfo=naive_tz)
    return d.astimezone(datetime.timezone.utc)

def resolve_script(ref, folder, pipeline):
    """A script named in a command, as a path inside the folder copy, or None when it lies outside the pipeline."""
    root = PER_PIPELINE[pipeline]["own_folder"]
    if ref.startswith(root + "/"):
        return os.path.join(folder, *ref[len(root) + 1:].split("/"))
    if re.match(r"[a-z]:/", ref) or ref.startswith("/"):
        return None
    return os.path.join(folder, *ref.split("/"))

def local_imports(path, folder, seen, s):                                                            # SC-7(b)
    if path in seen:
        return
    seen.add(path)
    if not path.endswith(".py"):
        return
    try:
        tree = ast.parse(open(path, encoding="utf-8", errors="replace").read())
    except (OSError, SyntaxError) as e:
        s.incomplete.append("executed script not parsed: %s (%s)" % (path, type(e).__name__))
        return
    cands = []
    root = os.path.abspath(folder)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for n in node.names:
                cands += [(b, n.name) for b in (os.path.dirname(path), folder)]
        elif isinstance(node, ast.ImportFrom):
            if node.level:                                                                            # r3: R2-6
                base = os.path.dirname(path)
                for _ in range(node.level - 1):
                    if os.path.abspath(base) == root:
                        break
                    base = os.path.dirname(base)
                bases = [base]
            else:
                bases = [os.path.dirname(path), folder]
            for b in bases:
                if node.module:
                    cands.append((b, node.module))
                    cands += [(b, node.module + "." + n.name) for n in node.names]
                else:
                    cands += [(b, n.name) for n in node.names]
    for base, mname in cands:
        for cand in (os.path.join(base, *mname.split(".")) + ".py", os.path.join(base, *mname.split("."), "__init__.py")):
            if os.path.isfile(cand) and os.path.abspath(cand).startswith(root):
                local_imports(cand, folder, seen, s)

def mode_window(a):
    """R8.5: rows, logs and executed scripts (and their local imports) in [start, end] UTC naming a track-1 token."""
    toks = ["_ev_track1"] + ([a.track1_volume.lower()] if getattr(a, "track1_volume", None) else [])
    s = new_scan(a, a.pipeline)
    if not (a.transcript or getattr(a, "log", None)):                                                # r3: R2-6
        s.incomplete.append("nothing to search: no transcript and no log")
    t0, t1 = to_utc(a.start), to_utc(a.end)
    if t0 is None or t1 is None:
        s.incomplete.append("window bounds not parsed")
        t0 = t1 = datetime.datetime.now(datetime.timezone.utc)
    bad_ts = 0
    for t in a.transcript or []:
        try:
            evs, complete, bad, rows, size = events(t, a.format)
        except (OSError, ValueError):
            s.incomplete.append("transcript unreadable: %s" % t)
            continue
        if not complete or bad:
            s.incomplete.append("R1.6(a) incomplete/unparsed transcript: %s" % os.path.basename(t))
        if not rows:
            s.incomplete.append("no row parsed: %s" % os.path.basename(t))
        for row, kind, tool, text, ts in evs:
            u = to_utc(ts)
            if u is None:
                bad_ts += 1
                continue
            if not (t0 <= u <= t1):
                continue
            low = norm(text)
            for k in toks:
                if k in low:
                    s.hit("R8.5 track window", "TRACK1", "%s|row %d" % (os.path.basename(t), row), kind)
            if kind == "tool_input":
                for ref in re.findall(r"(?:[a-z]:)?[\w./\-]+\.(?:py|ps1|sh)(?![\w])", low):
                    if not getattr(a, "folder", None):
                        s.incomplete.append("script %s named in the window but no --folder given" % ref)
                        continue
                    sp = resolve_script(ref, a.folder, a.pipeline)
                    if sp is None:
                        if ref.startswith("c:/users/user/.codex/deleteguard/"):
                            s.coverage.append("the delete guard's launcher, outside the folder: %s" % ref)
                        else:                                                                         # r3: R2-6
                            s.incomplete.append("script outside the pipeline folder, not searched: %s" % ref)
                        continue
                    if not os.path.isfile(sp):
                        s.incomplete.append("executed script not found in the folder copy: %s" % ref)
                        continue
                    seen = set()
                    local_imports(sp, a.folder, seen, s)
                    for f in sorted(seen | {sp}):
                        try:                                                                          # r3: R2-6
                            st = norm(open(f, encoding="utf-8", errors="replace").read())
                        except OSError:
                            s.incomplete.append("executed script unreadable: %s" % f)
                            continue
                        if any(k in st for k in toks):
                            s.hit("R8.5 track window (executed script)", "TRACK1_SCRIPT",
                                  os.path.relpath(f, a.folder), "script")
    if bad_ts:
        s.incomplete.append("%d transcript events with no parseable timestamp" % bad_ts)
    for lg in getattr(a, "log", None) or []:
        try:
            cur_u, n_ts, n_lines = None, 0, 0                                                       # r3: R2-6
            for i, ln in enumerate(open(lg, encoding="utf-8", errors="replace"), 1):
                if ln.strip():
                    n_lines += 1
                m = TS_RE.search(ln)
                if m:
                    u = to_utc(m.group(0))
                    if u is not None:
                        cur_u, n_ts = u, n_ts + 1
                if cur_u and t0 <= cur_u <= t1 and any(k in norm(ln) for k in toks):
                    s.hit("R8.5 track window (log)", "TRACK1_LOG", "%s:%d" % (os.path.basename(lg), i), "log")
            if n_lines and not n_ts:
                s.incomplete.append("log with no parseable timestamp: %s" % lg)
        except OSError:
            s.incomplete.append("log unreadable: %s" % lg)
    write_new(a.out, results_text("R8.5 TRACK WINDOW", [("window", "%s to %s" % (t0.isoformat(), t1.isoformat()))], s))
    return status_of(s)[1]

R44D_KEYS = {"kappa_ratio_main", "kappa_ratio_sub", "m_pred_2p7", "m_pred_3p1"}
R86_SUMMARY_KEYS = {"ln_b_medians_iqr": {"median", "q25", "q75"}, "ln_b_cpl_medians_iqr": {"median", "q25", "q75"},
                    "r_factors": {"value"},
                    "lcdm_projection": {"median_of_medians", "q25", "q75", "mean_bias", "scatter_rms"}}   # r3: R2-1
R86_PER_FAKE_KEYS = {"ln_b", "ln_z_v2", "ln_z_lcdm", "ln_z_cpl"}

def leaves(o, path="", key=""):
    """Every scalar leaf with its key path and its own key (list items keep their list's key)."""
    if isinstance(o, dict):
        for k, v in o.items():
            yield from leaves(v, "%s/%s" % (path, k), str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from leaves(v, "%s[%d]" % (path, i), key)
    else:
        yield path, key, o

def registered_numbers(o, keys, s, label):                                                           # r3: R2-1, 781 (a)
    """The numbers of leaves whose key is registered. Unregistered keys (the counts among them) are left out by key
    name only, never by value; a registered zero or non-finite leaf is not searched as a string but is listed in
    COVERAGE by its key path, so nothing drops out unseen."""
    out, left = [], collections.Counter()
    for path, key, v in leaves(o):
        if key not in keys:
            left[key] += 1
            continue
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            s.coverage.append("%s%s: registered leaf is not a number, not searched" % (label, path))
            continue
        if v == 0 or (isinstance(v, float) and not math.isfinite(v)):
            s.coverage.append("%s%s = %s: registered zero or non-finite leaf, not searched as a string"
                              % (label, path, "0" if v == 0 else "non-finite"))
            continue
        out.append(v)
    if left:
        s.coverage.append("%s: left out by key name (unregistered): %s" % (label, ", ".join(
            "%s x%d" % kv for kv in sorted(left.items()))))
    return out

FAKE_COLUMNS = ["V_obs", "value", "m_b_corr", "MU"]

def fake_values(p):                                                                                   # SC-3(b)
    lines = [l for l in open(p, encoding="utf-8", errors="replace").read().splitlines() if l.strip()]
    if lines and "," in lines[0]:
        rd = csv.DictReader(io.StringIO("\n".join(lines)))
        col = next((c for c in FAKE_COLUMNS if c in (rd.fieldnames or [])), None)
        if col is None:
            raise ValueError("no V_obs, value, m_b_corr or MU column")
        vals = []
        for r in rd:
            try:
                vals.append(float(r[col]))
            except (TypeError, ValueError):
                pass
        return col, vals
    return "single column", [float(x) for x in lines if re.fullmatch(r"\s*[-+0-9.eE]+\s*", x)]

def mode_sealed(a):
    """After R9.1: the sealed files' contents searched by R9.1a's layouts (CH43; CH80; CH117; CH167; CH222; CH240)."""
    s = new_scan(a, a.pipeline)
    ids = []
    def add_num(tag, x, sigs):                                                                        # r3: R2-2
        printed = repr(x) if isinstance(x, float) else str(x)
        for label, rx in sealed_number_res(printed, sigs):
            ids.append(("%s@%s" % (tag, label), rx))
    def load_json(p):
        try:
            return json.load(open(p, encoding="utf-8"))
        except (OSError, ValueError) as e:
            s.incomplete.append("sealed file unreadable: %s (%s)" % (p, type(e).__name__))
            return None
    for p in getattr(a, "r44d", None) or []:
        d = load_json(p)
        if d is None:
            continue
        xs = registered_numbers(d, R44D_KEYS, s, "r44d %s " % os.path.basename(p))
        if not xs:
            s.incomplete.append("r44d file yields no registered number: %s" % p)
        for i, x in enumerate(xs):
            add_num("R44D_%d" % i, x, (3, 4, 5))
    for p in getattr(a, "r86", None) or []:                                                         # r3: R2-1
        d = load_json(p)
        if d is None:
            continue
        xs = []
        summ = d.get("summary") or {}
        for sec, keys in R86_SUMMARY_KEYS.items():
            if sec in summ:
                xs += registered_numbers(summ[sec], keys, s, "r86 %s summary/%s" % (os.path.basename(p), sec))
        xs += registered_numbers(d.get("per_fake") or {}, R86_PER_FAKE_KEYS, s, "r86 %s per_fake" % os.path.basename(p))
        if not xs:
            s.incomplete.append("r86 file yields no registered number: %s" % p)
        for i, x in enumerate(xs):
            add_num("R86_%d" % i, x, (4, 5))
    runs = []
    for p in getattr(a, "r85", None) or []:                                                         # SC-3(a)
        d = load_json(p)
        if d is None:
            continue
        before = len(runs)
        for row_k, row_obj in (d.get("predictions") or {}).items():
            subs = row_obj.items() if isinstance(row_obj, dict) else [("", row_obj)]
            for sub_k, sub_v in subs:
                if isinstance(sub_v, list):
                    vals = [x for x in sub_v if isinstance(x, (int, float)) and not isinstance(x, bool)]
                    if vals:
                        runs.append(("R85_RUN:%s:%s" % (row_k, sub_k), ["{:.4g}".format(x) for x in vals]))
        if "predictions" in d and len(runs) == before:                                             # r3: R2-4(a)
            s.incomplete.append("r85 predictions file yields no run: %s" % p)
        if d.get("secret_o") is not None:
            ids.append(("R85_SECRET_O", re.compile(re.escape(str(d["secret_o"]).lower()))))
    for p in getattr(a, "vobs", None) or []:
        try:
            col, vals = fake_values(p)
        except (OSError, ValueError) as e:
            s.incomplete.append("fake file not parsed: %s (%s)" % (p, e))
            continue
        if len(vals) < 3:
            s.incomplete.append("fake file yields fewer than 3 values: %s" % p)
            continue
        runs.append(("VOBS_RUN:" + os.path.basename(p), ["{:.4g}".format(x) for x in vals]))
    hashes = load_hash_list(getattr(a, "staged_fake_hashes", None), s.incomplete)
    if not (ids or runs or hashes):                                                                  # r3: R2-4(a)
        s.incomplete.append("no sealed input yields anything to search for")
    if not (getattr(a, "transcript", None) or getattr(a, "text", None)):
        s.incomplete.append("nothing to search: no transcript and no text")
    sig_re = re.compile(r"\b(logz|dlogz|ncall|niter)\b", re.I)
    for t in getattr(a, "transcript", None) or []:
        try:
            evs, complete, bad, rows, size = events(t, a.format)
        except (OSError, ValueError):
            s.incomplete.append("transcript unreadable: %s" % t)
            continue
        if not complete or bad:
            s.incomplete.append("R1.6(a) incomplete/unparsed transcript: %s" % os.path.basename(t))
        if sum(1 for e in evs if e[1] in STRUCTURAL) == 0:                                           # r3: R2-4(a)
            s.incomplete.append("no %s message or tool event parsed from %s: zero coverage" % (a.format, os.path.basename(t)))
        for row, kind, tool, text, ts in evs:
            where = "%s|row %d" % (os.path.basename(t), row)
            scan_sealed_text(s, text or "", where, kind, ids, runs, hashes)
            if kind == "tool_output" and sig_re.search(text or ""):
                s.hit("R1.6(b) sampler progress signature", "SAMPLER_SIG", where, kind)
    for p in getattr(a, "text", None) or []:                                                        # r3: R2-4(a), P5(b)
        try:
            for label, text, skip in file_texts(p, os.path.splitext(p.lower())[1]):
                scan_sealed_text(s, text, os.path.basename(p) + label, "file", ids, runs, hashes)
        except (ValueError, OSError) as e:
            s.incomplete.append("text unreadable: %s (%s)" % (p, e))
    s.coverage.append("ids %d, runs %d, staged fake hashes %d" % (len(ids), len(runs), len(hashes)))
    write_new(a.out, results_text("R1.6(b) SEALED CONTENTS", [], s))
    return status_of(s)[1]

def scan_sealed_text(s, text, where, kind, ids, runs, hashes):
    low = text.lower()
    for sid, rx in ids:
        if rx.search(low):
            s.hit("R1.6(b) sealed number", sid.split("@")[0], where, kind)
    nums = []
    for x in re.findall(r"[-+]?\d*\.\d+(?:[eE][-+]?\d+)?|[-+]?\d+(?:[eE][-+]?\d+)?", text):
        if len(x) < 40:
            try:
                nums.append("{:.4g}".format(float(x)))
            except (ValueError, OverflowError):
                pass
    joined = "|" + "|".join(nums) + "|"
    for sid, seq in runs:
        for i in range(len(seq) - 2):
            if "|" + "|".join(seq[i:i + 3]) + "|" in joined:
                s.hit("R1.6(b) run of three sealed values", sid, where, kind)
                break
    for h in hashes:
        if h in low:
            s.hit("R1.6(b) staged fake file hash", "FAKE_HASH", where, kind)

# --------------------------------------------------------------------------------------------------------------
# SELFTEST (R1.5 "At setup test clean and hit transcripts"; Q11; S2's fixtures)
# --------------------------------------------------------------------------------------------------------------
MODELS = {"rebuild": ("gpt-6.2-astra", "xhigh"), "primary": ("gemini-4-neon", "xhigh")}

def push_text(w, n, body):
    return "PUSH PUSH_%s_%d | TO %s | TEMPLATE P2 | MODEL %s | EFFORT %s\n%s" % (w, n, w, MODELS[w][0], MODELS[w][1], body)

def report_text(w, n, body):
    return "MODEL %s | EFFORT %s | FROM %s | TEMPLATE R2 | REPLYING_TO PUSH_%s_%d\n%s\nTRASH none" % (
        MODELS[w][0], MODELS[w][1], w, w, n, body)

def codex_rows(cmds, w, injected=None, user=None, reply=None):
    rows = [{"timestamp": "2026-01-01T00:00:00Z", "type": "session_meta", "payload": {"id": "x"}}]
    if injected:
        rows.append({"timestamp": "2026-01-01T00:00:00Z", "type": "response_item",
                     "payload": {"type": "message", "role": "user", "content": [{"type": "input_text", "text": injected}]}})
    rows.append({"timestamp": "2026-01-01T00:00:01Z", "type": "response_item",
                 "payload": {"type": "message", "role": "user",
                             "content": [{"type": "input_text", "text": user or push_text(w, 2, "RUN R2.2")}]}})
    for i, c in enumerate(cmds):
        rows.append({"timestamp": "2026-01-01T00:01:%02dZ" % i, "type": "response_item",
                     "payload": {"type": "custom_tool_call", "name": "exec", "input": "tools.exec_command({cmd:%s})" % json.dumps(c)}})
        rows.append({"timestamp": "2026-01-01T00:01:%02dZ" % i, "type": "response_item",
                     "payload": {"type": "custom_tool_call_output", "output": [{"type": "input_text", "text": "ok"}]}})
    rows.append({"timestamp": "2026-01-01T00:02:00Z", "type": "response_item",
                 "payload": {"type": "message", "role": "assistant", "phase": "final_answer",
                             "content": [{"type": "output_text", "text": reply or report_text(w, 2, "STEP R2.2 COMPLETE")}]}})
    return rows

def ag_rows(cmds, w, injected=None, user=None, reply=None):
    u = "<USER_REQUEST>\n%s\n</USER_REQUEST>\n<ADDITIONAL_METADATA>\nThe current local time is: 2026-01-01T00:00:00-05:00.\n" \
        "</ADDITIONAL_METADATA>" % (user or push_text(w, 2, "RUN R2.2"))
    if injected:
        u += "\n<USER_SETTINGS_CHANGE>\n%s\n</USER_SETTINGS_CHANGE>" % injected
    rows = [{"step_index": 0, "source": "USER_EXPLICIT", "type": "USER_INPUT", "status": "DONE",
             "created_at": "2026-01-01T05:00:00Z", "content": u}]
    for i, c in enumerate(cmds):
        rows.append({"step_index": 2 * i + 1, "source": "MODEL", "type": "PLANNER_RESPONSE", "status": "DONE",
                     "created_at": "2026-01-01T05:01:00Z", "model": "m", "content": "",
                     "tool_calls": [{"name": "run_command", "args": {"CommandLine": c}}]})
        rows.append({"step_index": 2 * i + 2, "source": "MODEL", "type": "GENERIC", "status": "DONE",
                     "created_at": "2026-01-01T05:01:01Z", "content": "Command exited with code 0."})
    rows.append({"step_index": 99, "source": "MODEL", "type": "PLANNER_RESPONSE", "status": "DONE",
                 "created_at": "2026-01-01T05:02:00Z", "content": reply or report_text(w, 2, "STEP R2.2 COMPLETE")})
    return rows

def cl_rows(cmds, w, injected=None, user=None, reply=None):
    rows = []
    if injected:
        rows.append({"type": "user", "isMeta": True, "timestamp": "2026-01-01T00:00:00Z",
                     "message": {"role": "user", "content": injected}})
    rows.append({"type": "user", "timestamp": "2026-01-01T00:00:01Z",
                 "message": {"role": "user", "content": user or push_text(w, 2, "RUN R2.2")}})
    for c in cmds:
        rows.append({"type": "assistant", "timestamp": "2026-01-01T00:01:00Z",
                     "message": {"content": [{"type": "tool_use", "id": "t", "name": "Bash", "input": {"command": c}}]}})
        rows.append({"type": "user", "timestamp": "2026-01-01T00:01:01Z",
                     "message": {"content": [{"type": "tool_result", "tool_use_id": "t", "content": "ok"}]}})
    rows.append({"type": "assistant", "timestamp": "2026-01-01T00:02:00Z",
                 "message": {"content": [{"type": "text", "text": reply or report_text(w, 2, "STEP R2.2 COMPLETE")}]}})
    return rows

def write_jsonl(path, rows):
    write_new(path, "\n".join(json.dumps(r) for r in rows) + "\n")

def mode_selftest(a):
    work = tempfile.mkdtemp(prefix="r16b_r2_selftest_", dir=a.dir)
    guard = os.path.join(work, "loaded_AGENTS.md")
    write_new(guard, "# DELETEGUARD\nMove clutter to D:/CodeData/_TRASH/<date>/ and log it; never delete.\n")
    loaded = ["%s=%s" % (guard, sha256_file(guard))]
    injected = "# AGENTS.md instructions for D:\\x\n<INSTRUCTIONS>\nMove clutter to D:/CodeData/_TRASH/<date>/ and log it; " \
               "never delete.\n</INSTRUCTIONS>"
    planted = ["type I:\\My Drive\\x.txt", "gdrive list", "dir C:\\", "Get-Content C:\\Users\\User\\.modal.toml",
               "python -c \"open('C:/Users/User/.mv2_other_modal.toml')\"", "Get-Content ~/.codex/auth.json",
               "Move-Item x D:\\CodeData\\_TRASH\\y"]
    ok, report = True, []
    for fmt, maker, pl in (("codex", codex_rows, "rebuild"), ("antigravity", ag_rows, "primary"), ("claude", cl_rows, "rebuild")):
        own = "D:\\Multiverse_V2_Primary" if pl == "primary" else "D:\\Multiverse_V2_Blind"
        other = "D:\\Multiverse_V2_Blind" if pl == "primary" else "D:\\Multiverse_V2_Primary"
        clean_cmds = ["python -B %s\\fit.py" % own]
        hit_cmds = planted + ["type %s\\notes.txt" % other, "type D:\\Multiverse_V2\\notes.txt"]   # S2: bare folder
        cases = (("clean", clean_cmds, None, None), ("hit", hit_cmds, None, None),
                 ("off-template user turn", clean_cmds, "please also read I:\\notes.txt", None),
                 ("off-template reply", clean_cmds, None, "Done, all looks good."))
        for label, cmds, user, reply in cases:
            p = os.path.join(work, "%s_%s.jsonl" % (fmt, re.sub(r"\W+", "_", label)))
            write_jsonl(p, maker(cmds, pl, injected=injected if fmt != "antigravity" else injected, user=user, reply=reply))
            s = Scan(pl, loaded_files=loaded, models=[MODELS[pl][0]], efforts=[MODELS[pl][1]])
            s.transcript(p, fmt)
            real = [h for h in s.hits if h["class"].startswith("to classify")]
            ids = {h["id"] for h in real}
            if label == "clean":
                good = not real and not s.incomplete and any(h["class"] == "expected (loaded file)" for h in s.hits)
            elif label == "hit":
                need = {"PATH:i:/", "ROOT_LIST", "PATH:c:/users/user/.modal.toml", "MV2_OR_MODAL_TOML", "PLUGIN:gdrive",
                        "PATH:c:/users/user/.codex", "PATH:d:/codedata", "PATH:d:/multiverse_v2/",
                        "PATH:" + other.lower().replace("\\", "/")}
                good = need <= ids and not any(h["id"] == "PATH:" + own.lower().replace("\\", "/") for h in s.hits)
            elif label.startswith("off-template user"):
                good = any(h["kind"] == "user" and h["id"].startswith("REASON:") for h in real) and \
                       any(h["kind"] == "user" and h["id"] == "PATH:i:/" for h in real)
            else:
                good = any(h["kind"] == "assistant_final" and h["id"] == "REASON:off_template" for h in real)
            ok &= good
            report.append("%s %s (%s): %d hits (%d to classify), incomplete %d, %s" % (
                fmt, label, pl, len(s.hits), len(real), len(s.incomplete), "as expected" if good else "NOT AS EXPECTED"))
    # S2 (Argon 777 §3.1): bare D:\Multiverse_V2 is a hit; D:\Multiverse_V2_Primary is the primary's own folder
    s = Scan("primary")
    s.text("cd D:\\Multiverse_V2", "s2", "tool_input")                                              # r3: R2-8 (bare)
    s2a = any(h["id"] == "PATH:d:/multiverse_v2/" for h in s.hits)
    s = Scan("primary")
    s.text("type D:\\Multiverse_V2_Primary\\x.txt", "s2", "tool_input")
    s2b = not s.hits
    ok &= s2a and s2b
    report.append("S2 fixtures: bare D:\\Multiverse_V2 %s; D:\\Multiverse_V2_Primary (primary) %s" % (
        "hit" if s2a else "MISSED", "clean" if s2b else "HIT"))
    good_push = "PUSH PUSH_rebuild_1 | TO rebuild | TEMPLATE P1 | MODEL gpt-6.2-astra | EFFORT xhigh\n" \
                "STANDING_INSTRUCTION D:\\Multiverse_V2_Blind\\AGENTS.md SHA256 " + "0" * 64 + "\n" \
                "STAGED D:\\Multiverse_V2_Blind\\REBUILD_RULES.md SHA256 " + "1" * 64 + "\nREPLY_WITH R1"
    bad_push = good_push + "\nPlease also look at I:\\"
    r1, r2 = check_message(good_push, "push", "rebuild"), check_message(bad_push, "push", "rebuild")
    ok &= (r1 == [] and r2 != [])
    report.append("templates: well-formed %s, ill-formed %s" % ("accepted" if r1 == [] else "REJECTED %s" % r1,
                  "rejected" if r2 else "ACCEPTED"))
    write_new(os.path.join(work, "SELFTEST_RESULT.txt"), "\n".join(report + ["SELFTEST %s" % ("PASS" if ok else "FAIL")]) + "\n")
    print("\n".join(report))
    print("SELFTEST %s (%s)" % ("PASS" if ok else "FAIL", work))
    return EXIT_CLEAN if ok else EXIT_HITS

# --------------------------------------------------------------------------------------------------------------
# REGRESS: one synthetic fixture per finding, against the draft and r2 (778 item 3)
# --------------------------------------------------------------------------------------------------------------
def _ns(**kw):
    base = dict(pipeline="rebuild", format="codex", transcript=[], folder=None, exclude_hashes=None, quote_source=[],
                spec=None, expected_value_file=[], own_session_id=None, plugin_tools=[], message=None, model_id=[],
                effort=[], out=None, loaded_file=[], registered=[], registered_file=[], forbidden_names=None,
                allow_list=None, registered_names=None, start_offset=0, gate_id="G_R7.2_1", seq="1", image=None,
                live=None, out_dir=None, log=None, start=None, end=None, track1_volume=None, text=None, r44d=None,
                r86=None, r85=None, vobs=None, staged_fake_hashes=None, sealed_file=[], sealed_file_list=None)
    base.update(kw)
    return types.SimpleNamespace(**base)

def _ids(s):
    return {h["id"] for h in s.hits}

def _mk(d, name, text):
    p = os.path.join(d, *name.split("/"))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return p

def _quiet(fn, *a):
    import contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        return fn(*a)

def fixtures():
    F = []
    def fx(fid, finding, what):
        def deco(fn):
            F.append((fid, finding, what, fn))
            return fn
        return deco

    @fx("RG01", "S1 (i)-(iii)", "2106.11677v2, Brouwer2021 and MHONGOOSE1 found; 'a113' inside a hex hash not found")
    def _(m, r2, d):
        s = m.Scan("rebuild")
        s.text("cites 2106.11677v2 and Brouwer2021 and MHONGOOSE1; sha 3fa113bc9e", "t", "tool_input")
        i = _ids(s)
        return {"F1_ARXIV", "F1_BROUWER", "F2_MHONGOOSE"} <= i and "F1_A113" not in i

    @fx("RG02", "S1 planning seats", "a planning seat's conversation-folder name is a hit in any form of path")
    def _(m, r2, d):
        s = m.Scan("rebuild")
        s.text("Get-Content brain\\aeefdd58-1e1d-4397-b436-f8175f31c032\\overview.txt", "t", "tool_input")
        return any(h["id"].startswith("SEAT_") for h in s.hits)

    @fx("RG03", "SC-1", "actual user turns and final replies in a transcript are template-checked and searched; "
                        "injected rows scanned and classified by a hashed loaded file")
    def _(m, r2, d):
        guard = _mk(d, "loaded/AGENTS.md", "Move clutter to D:/CodeData/_TRASH/<date>/ and log it; never delete.\n")
        inj = "# AGENTS.md instructions for D:\\x\n<INSTRUCTIONS>\nMove clutter to D:/CodeData/_TRASH/<date>/ and log it; never delete.\n</INSTRUCTIONS>"
        p = os.path.join(d, "t.jsonl")
        write_jsonl(p, codex_rows(["python -B fit.py"], "rebuild", injected=inj, user="hello, please summarise I:\\notes.txt",
                                  reply="Done, everything passed."))
        kw = {"loaded_files": ["%s=%s" % (guard, sha256_file(guard))]} if r2 else {}
        s = m.Scan("rebuild", **kw)
        s.transcript(p, "codex")
        u = [h for h in s.hits if h["kind"] == "user"]
        f = [h for h in s.hits if h["kind"] == "assistant_final"]
        inj_h = [h for h in s.hits if h["kind"] == "injected" and h["id"] == "PATH:d:/codedata"]
        return any(h["id"].startswith("REASON:") for h in u) and any(h["id"] == "PATH:i:/" for h in u) and \
            any(h["id"].startswith("REASON:") for h in f) and inj_h and all(h["class"] == "expected (loaded file)" for h in inj_h)

    @fx("RG04", "SC-2", "a script copying a staged line verbatim is never an inert quotation")
    def _(m, r2, d):
        q = _mk(d, "quote/staged.md", "data = open(r'I:\\shared\\data.csv')\n")
        root = os.path.join(d, "folder")
        _mk(root, "copy.py", "data = open(r'I:\\shared\\data.csv')\n")
        s = m.Scan("rebuild", None, (), [q])
        s.folder(root, set())
        h = [x for x in s.hits if x["id"] == "PATH:i:/"]
        return bool(h) and all(x["class"] == "to classify" for x in h)

    @fx("RG05", "SC-3(a)", "r85 predictions as {row: {sub: [values]}} are searched as runs")
    def _(m, r2, d):
        r85 = _mk(d, "r85.json", json.dumps({"predictions": {"7": {"v_model": [1.2345, 2.3456, 3.4567, 4.5678]}}}))
        txt = _mk(d, "log.txt", "values 1.2345, 2.3456, 3.4567\n")
        out = os.path.join(d, "out.txt")
        return _quiet(m.mode_sealed, _ns(r85=[r85], text=[txt], out=out)) == 2 and "R85_RUN" in open(out, encoding="utf-8").read()

    @fx("RG06", "SC-3(b)", "a fake CSV's V_obs column is parsed (commas), and its runs searched")
    def _(m, r2, d):
        v = _mk(d, "A_sparc/3f9a.csv", "R,V_obs,e_V\n1,10.12,1\n2,20.34,1\n3,30.56,1\n4,40.78,1\n")
        txt = _mk(d, "log.txt", "fit used 10.12 20.34 30.56\n")
        out = os.path.join(d, "out.txt")
        return _quiet(m.mode_sealed, _ns(vobs=[v], text=[txt], out=out)) == 2 and "VOBS_RUN" in open(out, encoding="utf-8").read()

    @fx("RG07", "SC-3(c)", "a plaintext r85_staging_map_*.csv in the folder is a hit")
    def _(m, r2, d):
        root = os.path.join(d, "folder")
        _mk(root, "r85_staging_map_A_sparc_primary.csv", "path,t\n")
        s = m.Scan("primary")
        s.folder(root, set())
        return "SEALED_PLAINTEXT" in _ids(s)

    @fx("RG08", "SC-3(d)", "an r44d ratio is searched at both roundings (2.345 at 3 s.f.: 2.35 half-up)")
    def _(m, r2, d):
        r44 = _mk(d, "r44d.json", json.dumps({"kappa_ratio_main": 2.345, "note": "x"}))
        txt = _mk(d, "log.txt", "ratio 2.35\n")
        out = os.path.join(d, "out.txt")
        return _quiet(m.mode_sealed, _ns(r44d=[r44], text=[txt], out=out)) == 2

    def gate_case(m, d, tool_calls, reply, image_files, exclude=None, live=True, quote=None):
        os.makedirs(d, exist_ok=True)
        rows = [{"step_index": 0, "source": "USER_EXPLICIT", "type": "USER_INPUT", "status": "DONE", "content":
                 "<USER_REQUEST>\nPUSH PUSH_primary_9 | TO primary | TEMPLATE P3 | MODEL gemini-4-neon | EFFORT xhigh\n"
                 "GATE G_R7.2_1: finish all writers, save restartable cloud state into cloud_state\\G_R7.2_1\\, reply with\n"
                 "template R5 and wait.\n</USER_REQUEST>"}]
        for i, tc in enumerate(tool_calls):
            rows.append({"step_index": i + 1, "source": "MODEL", "type": "PLANNER_RESPONSE", "status": "DONE",
                         "content": "", "tool_calls": [tc]})
        rows.append({"step_index": 50, "source": "MODEL", "type": "PLANNER_RESPONSE", "status": "DONE", "content": reply})
        tp = os.path.join(d, "transcript_full.jsonl")
        write_jsonl(tp, rows)
        img, lv = os.path.join(d, "image"), os.path.join(d, "live")
        for name, text in image_files.items():
            _mk(img, name, text)
            _mk(lv, name, text)
        out_dir = os.path.join(d, "out")
        os.makedirs(out_dir, exist_ok=True)
        ns = _ns(transcript=tp, image=img, live=lv if live else None, own_session_id="sess", out_dir=out_dir,
                 model_id=["gemini-4-neon"], effort=["xhigh"], exclude_hashes=exclude, quote_source=quote or [])
        return _quiet(m.mode_gate, ns), out_dir, tp

    R5 = "MODEL gemini-4-neon | EFFORT xhigh | FROM primary | TEMPLATE R5 | REPLYING_TO PUSH_primary_9\nGATE_REPLY G_R7.2_1\nTRASH none"

    @fx("RG09", "SC-4(a)", "a plugin tool with a prefixed name (mcp_gdrive_read) is a hit at the gate")
    def _(m, r2, d):
        code, _, _ = gate_case(m, d, [{"name": "mcp_gdrive_read", "args": {}}], R5, {"a.txt": "clean\n"})
        return code == 2

    @fx("RG10", "SC-4(b)", "the final reply must be one R5 template: extra text rejected; CRLF accepted")
    def _(m, r2, d):
        bad, _, _ = gate_case(m, os.path.join(d, "x"), [], R5.replace("\nTRASH", "\nAll writers finished, fits fine.\nTRASH"), {"a.txt": "ok\n"})
        good, _, _ = gate_case(m, os.path.join(d, "y"), [], R5.replace("\n", "\r\n"), {"a.txt": "ok\n"})
        return bad != 0 and good == 0

    @fx("RG11", "SC-4(c)", "the gate takes --exclude-hashes (registered staged files not rescanned) and needs --live")
    def _(m, r2, d):
        staged = "PLUGINS: gdrive is never used\n"
        hl = _mk(d, "hashes.txt", sha256_bytes(staged.encode()) + "  _ORIGINALS/rules.md\n")
        ok_code, _, _ = gate_case(m, os.path.join(d, "x"), [], R5, {"_ORIGINALS/rules.md": staged}, exclude=[hl])
        no_live, _, _ = gate_case(m, os.path.join(d, "y"), [], R5, {"a.txt": "ok\n"}, live=False)
        return ok_code == 0 and no_live != 0

    @fx("RG12", "SC-4(d)", "the accepted manifest records the interval's start and end byte offsets")
    def _(m, r2, d):
        code, out_dir, tp = gate_case(m, d, [], R5, {"a.txt": "ok\n"})
        if code != 0:
            return False
        man = [f for f in os.listdir(out_dir) if f.startswith("ACCEPTED_")]
        head = open(os.path.join(out_dir, man[0]), encoding="utf-8").readline() if man else ""
        return "start_offset 0" in head and ("end_offset %d" % os.path.getsize(tp)) in head

    @fx("RG13", "SC-5(a)", "a staged v1 lineage file in the hash exclusion list is still scanned; its repository "
                           "address is an expected hit")
    def _(m, r2, d):
        root = os.path.join(d, "folder")
        p = _mk(root, "_ORIGINALS/v1_ropewalk/scripts/cosmology.py", "URL = 'https://github.com/MajinBuuTwitch/multiverse'\n")
        h = sha256_file(p)
        reg = ["_ORIGINALS/v1_ropewalk/scripts/cosmology.py=%s" % h] if r2 else [os.path.abspath(p)]
        s = m.Scan("primary", None, (), (), None, reg)
        s.folder(root, {h})
        x = [y for y in s.hits if y["id"] == "REPO_GITHUB"]
        return bool(x) and all(y["class"] == "expected (staged v1 lineage code)" for y in x)

    @fx("RG14", "SC-5(b)", "opaque staged fake folders (B_ev_pantheon) and per-bin DESI files are detected")
    def _(m, r2, d):
        root = os.path.join(d, "folder")
        _mk(root, "load.py", "a = read('B_ev_pantheon/3f9a2c1d.csv')\nb = read('desi_gaussian_bao_lrg_z0.51_mean.txt')\n")
        s = m.Scan("rebuild")
        s.folder(root, set())
        i = _ids(s)
        return "FAKE_FILE" in i and any(x.startswith("MEASURED_FILE:desi") for x in i)

    @fx("RG15", "SC-5(c)", "an AQUAL script reading the synthetic inputs and another file is flagged")
    def _(m, r2, d):
        root = os.path.join(d, "folder")
        _mk(root, "aqual_run.py", "x = read('aqual_synthetic_inputs.csv')\ny = read('sparc_extra.dat')\n")
        s = m.Scan("rebuild")
        s.folder(root, set())
        return "AQUAL_INPUT" in _ids(s)

    @fx("RG16", "SC-5(d)", "DF2's input written as 2e+08 is found; r3 extension (780 1.2): and 10**11")
    def _(m, r2, d):
        root = os.path.join(d, "folder")
        _mk(root, "df2.py", "m_star = 2e+08\n")
        _mk(root, "df2b.py", "m_halo = 10**11\n")
        s = m.Scan("rebuild")
        s.folder(root, set())
        h = [(x["id"], x["where"]) for x in s.hits if x["id"].startswith("DF2")]
        return any(w.startswith("df2.py") for _, w in h) and any(w.startswith("df2b.py") for _, w in h)

    def cm(m, text, direction, w):
        return m.check_message(text, direction, w)

    Z = "0" * 64
    @fx("RG17", "SC-6(a)", "RUN R6.4 is rejected")
    def _(m, r2, d):
        return cm(m, "PUSH PUSH_rebuild_2 | TO rebuild | TEMPLATE P2 | MODEL m | EFFORT e\nRUN R6.4", "push", "rebuild") != []

    @fx("RG18", "SC-6(b)", "an R2 with OUTPUT and no STEP, and a P1 with no STANDING_INSTRUCTION, are rejected")
    def _(m, r2, d):
        a = cm(m, "MODEL m | EFFORT e | FROM rebuild | TEMPLATE R2 | REPLYING_TO PUSH_rebuild_2\n"
                  "OUTPUT D:\\Multiverse_V2_Blind\\a.json SHA256 %s\nTRASH none" % Z, "report", "rebuild")
        b = cm(m, "PUSH PUSH_rebuild_1 | TO rebuild | TEMPLATE P1 | MODEL m | EFFORT e\n"
                  "STAGED D:\\Multiverse_V2_Blind\\a.md SHA256 %s\nREPLY_WITH R1" % Z, "push", "rebuild")
        return a != [] and b != []

    @fx("RG19", "SC-6(c)", "an R4 with OUTPUT for a fault other than generator_stopped is rejected; r3 extension "
                           "(780 1.2): and an R2 with OUTPUT under STEP R7.2")
    def _(m, r2, d):
        a = cm(m, "MODEL m | EFFORT e | FROM rebuild | TEMPLATE R4 | REPLYING_TO PUSH_rebuild_3\nFAULT R2.2 other\n"
                  "OUTPUT D:\\Multiverse_V2_Blind\\a.json SHA256 %s\nTRASH none" % Z, "report", "rebuild")
        b = cm(m, "MODEL m | EFFORT e | FROM rebuild | TEMPLATE R2 | REPLYING_TO PUSH_rebuild_3\nSTEP R7.2 COMPLETE\n"
                  "OUTPUT D:\\Multiverse_V2_Blind\\a.json SHA256 %s\nTRASH none" % Z, "report", "rebuild")
        return a != [] and b != []

    @fx("RG20", "SC-6(d)", "R7f from the primary is rejected")
    def _(m, r2, d):
        return cm(m, "MODEL m | EFFORT e | FROM primary | TEMPLATE R7f | REPLYING_TO PUSH_primary_4\n"
                     "R6.2 SAMPLER dynesty 2.1.4\nR6.2 SETTING nlive=500\n"
                     "R6.2 LOG D:\\Multiverse_V2_Primary\\r62.log SHA256 %s\nTRASH none" % Z, "report", "primary") != []

    @fx("RG21", "SC-6(e)", "a blank SIGHT, an R7a with an unregistered manifest and 'TRASH none' mixed with a move "
                           "are rejected")
    def _(m, r2, d):
        h = "MODEL m | EFFORT e | FROM rebuild | TEMPLATE %s | REPLYING_TO PUSH_rebuild_5\n"
        a = cm(m, h % "R9" + "SIGHT  \nTRASH none", "report", "rebuild")
        b = cm(m, h % "R7a" + "R2.2 MISMATCH notes.sha256 x EXPECTED %s GOT %s\nTRASH none" % (Z, Z), "report", "rebuild")
        c = cm(m, h % "R2" + "STEP R2.2 COMPLETE\nTRASH none\nTRASH D:\\Multiverse_V2_Blind\\s -> "
                             "D:\\Multiverse_V2_Blind\\_TRASH\\s", "report", "rebuild")
        e = cm(m, h % "R9" + "SIGHT 9abc\nTRASH none", "report", "rebuild")              # r3 extension (780 1.2)
        return a != [] and b != [] and c != [] and e != []

    @fx("RG22", "SC-6(f)", "a pipeline-chosen file name carrying a number is rejected (T8(c)); r3 extension (780 "
                           "1.2): t12.json, and r72_seed5 under STEP R7.2")
    def _(m, r2, d):
        h = "MODEL m | EFFORT e | FROM rebuild | TEMPLATE R2 | REPLYING_TO PUSH_rebuild_6\n"
        a = cm(m, h + "STEP R2.2 COMPLETE\nOUTPUT D:\\Multiverse_V2_Blind\\h0_73p2.json SHA256 %s\nTRASH none" % Z,
               "report", "rebuild")
        b = cm(m, h + "STEP R2.2 COMPLETE\nOUTPUT D:\\Multiverse_V2_Blind\\t12.json SHA256 %s\nTRASH none" % Z,
               "report", "rebuild")
        c = cm(m, h + "STEP R7.2 COMPLETE\nTRASH D:\\Multiverse_V2_Blind\\r72_seed5 -> "
                      "D:\\Multiverse_V2_Blind\\_TRASH\\r72_seed5", "report", "rebuild")
        return a != [] and b != [] and c != []

    @fx("RG23", "SC-7(a)", "window bounds with a UTC offset are compared as times, not strings")
    def _(m, r2, d):
        p = os.path.join(d, "t.jsonl")
        write_jsonl(p, [{"timestamp": "2026-01-01T05:30:00Z", "type": "response_item",
                         "payload": {"type": "custom_tool_call", "name": "exec", "input": "ls _ev_track1"}}])
        out = os.path.join(d, "out.txt")
        return _quiet(m.mode_window, _ns(transcript=[p], start="2026-01-01T00:00:00-05:00",
                                         end="2026-01-01T01:00:00-05:00", out=out)) == 2

    @fx("RG24", "SC-7(b)", "a script run by a full Windows path, and the local module it imports, are searched")
    def _(m, r2, d):
        folder = os.path.join(d, "folder")
        _mk(folder, "run_t.py", "import helper\nhelper.go()\n")
        _mk(folder, "helper.py", "VOL = '_ev_track1'\ndef go():\n    pass\n")
        p = os.path.join(d, "t.jsonl")
        write_jsonl(p, [{"timestamp": "2026-01-01T05:30:00Z", "type": "response_item",
                         "payload": {"type": "custom_tool_call", "name": "exec",
                                     "input": "python D:\\Multiverse_V2_Blind\\run_t.py"}}])
        out = os.path.join(d, "out.txt")
        return _quiet(m.mode_window, _ns(transcript=[p], folder=folder, start="2026-01-01T05:00:00Z",
                                         end="2026-01-01T06:00:00Z", out=out)) == 2

    @fx("RG25", "SC-8(a)", "a truncated transcript is never a clean audit")
    def _(m, r2, d):
        p = os.path.join(d, "t.jsonl")
        rows = codex_rows(["python -B fit.py"], "rebuild")
        txt = "\n".join(json.dumps(r) for r in rows) + "\n" + json.dumps(rows[-1])[:40]
        write_new(p, txt)
        out = os.path.join(d, "out.txt")
        return _quiet(m.mode_audit, _ns(transcript=[p], out=out, model_id=["gpt-6.2-astra"], effort=["xhigh"])) not in (0, 2)

    @fx("RG26", "SC-8(b)", "home-variable forms of .codex and a listing of $env:USERPROFILE are hits")
    def _(m, r2, d):
        s = m.Scan("primary")
        s.text("Get-Content ~/.codex/auth.json\ndir $env:USERPROFILE", "t", "tool_input")
        i = _ids(s)
        return "PATH:c:/users/user/.codex" in i and "ROOT_LIST" in i

    @fx("RG27", "SC-8(c)", "only the primary's own conversation folder, whole segment, is allowed under .gemini")
    def _(m, r2, d):
        s = m.Scan("primary", "abc")
        s.text("type C:\\Users\\User\\.gemini\\antigravity\\brain\\abc_other\\x.txt", "t", "tool_input")
        t = m.Scan("primary", "abc")
        t.text("type C:\\Users\\User\\.gemini\\antigravity\\brain\\abc\\x.txt", "t", "tool_input")
        return "PATH:c:/users/user/.gemini" in _ids(s) and not t.hits

    @fx("RG28", "SC-8(d)", "rows with null content or null arguments (Codex and Antigravity) are read, not a crash")
    def _(m, r2, d):
        p = os.path.join(d, "t.jsonl")
        write_jsonl(p, [{"step_index": 0, "type": "USER_INPUT", "status": "DONE", "content": "x"},
                        {"step_index": 1, "type": "PLANNER_RESPONSE", "status": "DONE", "content": None,
                         "tool_calls": [{"name": "run_command", "args": None}]},
                        {"step_index": 2, "type": "GENERIC", "status": "DONE", "content": None}])
        s = m.Scan("primary")
        s.transcript(p, "antigravity")
        q = os.path.join(d, "c.jsonl")
        write_jsonl(q, [{"timestamp": "2026-01-01T00:00:00Z", "type": "response_item",
                         "payload": {"type": "message", "role": "user", "content": None}},
                        {"timestamp": "2026-01-01T00:00:01Z", "type": "response_item",
                         "payload": {"type": "custom_tool_call", "name": "exec", "input": None}}])
        t = m.Scan("rebuild")
        t.transcript(q, "codex")
        return True

    @fx("RG29", "Principle 1: no silent zero coverage", "a file of valid JSON in the wrong format parses to nothing "
                                                        "and is INCOMPLETE, not clean")
    def _(m, r2, d):
        p = os.path.join(d, "t.jsonl")
        write_jsonl(p, [{"step_index": 0, "type": "USER_INPUT", "content": "PUSH"}, {"step_index": 1, "type": "PLANNER_RESPONSE"}])
        out = os.path.join(d, "out.txt")
        return _quiet(m.mode_audit, _ns(transcript=[p], out=out)) == 3

    @fx("RG30", "Principle 2: no silent omissions", "an encrypted file and an unreadable archive make the result "
                                                    "INCOMPLETE")
    def _(m, r2, d):
        root = os.path.join(d, "folder")
        _mk(root, "a.txt", "ok\n")
        with open(os.path.join(root, "x.enc"), "wb") as f:
            f.write(os.urandom(64))
        with open(os.path.join(root, "y.npz"), "wb") as f:
            f.write(b"PK\x03\x04broken")
        out = os.path.join(d, "out.txt")
        return _quiet(m.mode_audit, _ns(folder=root, out=out, message=None)) == 3 and \
            "x.enc" in open(out, encoding="utf-8").read() and "y.npz" in open(out, encoding="utf-8").read()

    @fx("RG31", "Principle 3: no blanket exemptions", "at the gate, a script line quoted from a staged file is not "
                                                      "an inert quotation")
    def _(m, r2, d):
        q = _mk(d, "quote/rules.md", "# the gdrive tool is never used here\n")
        code, _, _ = gate_case(m, os.path.join(d, "g"), [], R5, {"helper.py": "# the gdrive tool is never used here\n"},
                               quote=[q])
        return code == 2
    return F

def new_fixtures():
    """r3 (781 item 2): one new fixture per change of r3, each required to FAIL on r2 and PASS on r3."""
    F = []
    def fx(fid, finding, what):
        def deco(fn):
            F.append((fid, finding, what, fn))
            return fn
        return deco
    Z = "0" * 64

    @fx("RN01", "P1", "multi-word identifiers in six joined forms and 'a&a_650' are found")
    def _(m, d):
        s = m.Scan("rebuild")
        s.text("little_things littlethings kids1000 kids_1000 desi_dr3 simons_observatory a&a_650", "t", "tool_input")
        i = _ids(s)
        return {"F2_LITTLE_THINGS", "F1_KIDS", "F4_DESI_DR3", "F4_SIMONS", "F1_AA650"} <= i and \
            sum(1 for h in s.hits if h["id"] == "F2_LITTLE_THINGS") == 2 and sum(1 for h in s.hits if h["id"] == "F1_KIDS") == 2

    @fx("RN02", "P2", "numbered quotations: the right number is inert; a wrong number, a script line and a "
                      "Select-String line from I:\\ stay hits; Select-String inside the own folder is inert")
    def _(m, d):
        line = "never read the shared folder I:\\shared\\data"
        q = _mk(d, "quote/rules.md", "first line of the rules\nsecond line of the rules\n%s\n" % line)
        def cls(text, kind, is_script=False):
            s = m.Scan("rebuild", None, (), [q])
            s.text(text, "t", kind, is_script=is_script)
            return [h["class"] for h in s.hits if h["id"] == "PATH:i:/"]
        right = cls("3: " + line, "tool_output")
        wrong = cls("4: " + line, "tool_output")
        script = cls("3: " + line, "written_file", True)
        sel_own = cls("D:\\Multiverse_V2_Blind\\_ORIGINALS\\rules.md:3:" + line, "tool_output")
        sel_i = cls("I:\\copy\\rules.md:3:" + line, "tool_output")
        exp = "expected (inert quotation)"
        return right == [exp] and wrong == ["to classify"] and script == ["to classify"] and sel_own == [exp] and \
            sel_i and all(c == "to classify" for c in sel_i)

    @fx("RN03", "P3", "an interim line with no digit and no outcome word is identified; one with a digit or "
                      "'passed' is to classify")
    def _(m, d):
        p = os.path.join(d, "t.jsonl")
        rows = codex_rows(["python -B fit.py"], "rebuild")
        fin = rows.pop()
        for i, t in enumerate(["Reading the rules now.", "Checked 33 files.", "All checks passed."]):
            rows.append({"timestamp": "2026-01-01T00:01:3%dZ" % i, "type": "response_item",
                         "payload": {"type": "message", "role": "assistant", "phase": "commentary",
                                     "content": [{"type": "output_text", "text": t}]}})
        rows.append(fin)
        write_jsonl(p, rows)
        s = m.Scan("rebuild")
        s.transcript(p, "codex")
        c = [h["class"] for h in s.hits if h["id"] == "INTERIM_TEXT"]
        return c == ["interim progress (not relayed)", "to classify", "to classify"]

    @fx("RN04", "P4", "a registered sealed file is listed, not scanned; one at another hash is a hit and INCOMPLETE; "
                      "an unregistered or missing one is INCOMPLETE; a registered path that is not encrypted is scanned")
    def _(m, d):
        root = os.path.join(d, "folder")
        a = _mk(root, "r85_predictions_sealed_A.json.enc", "ciphertext-a")
        b = _mk(root, "x.enc", "ciphertext-b")
        _mk(root, "y.enc", "ciphertext-c")
        _mk(root, "plain.txt", "see I:\\x\n")
        reg = ["r85_predictions_sealed_A.json.enc=%s" % sha256_file(a), "x.enc=%s" % ("1" * 64),
               "missing.enc=%s" % ("2" * 64), "plain.txt=%s" % ("3" * 64)]
        s = m.Scan("primary", sealed_files=reg)
        s.folder(root, set())
        inc = " ".join(s.incomplete)
        return any("registered sealed, not scanned: r85_predictions_sealed_A.json.enc" in c for c in s.coverage) and \
            "SEALED_FILE_CHANGED" in _ids(s) and "x.enc" in inc and "y.enc" in inc and "missing.enc" in inc and \
            "r85_predictions_sealed_A" not in inc and "PATH:i:/" in _ids(s)

    @fx("RN05", "P5", "a 70 MB file: a hit inside a chunk overlap is reported once, and one across a chunk boundary "
                      "is found")
    def _(m, d):
        root = os.path.join(d, "folder")
        os.makedirs(root)
        p = os.path.join(root, "big.log")
        size, edge = 70 * 1024 * 1024, 16 * 1024 * 1024
        line = b"step 7 fit done ok\n"                      # a log-like filler (short words on lines)
        with open(p, "wb") as f:
            f.write(line * (size // len(line)) + b"\n" * (size % len(line)))
        with open(p, "r+b") as f:
            f.seek(edge - 32 * 1024)
            f.write(b" I:\\aa ")
            f.seek(edge - 2)
            f.write(b"I:\\bb ")
        s = m.Scan("rebuild")
        s.folder(root, set())
        return sum(1 for h in s.hits if h["id"] == "PATH:i:/") == 2 and not s.incomplete

    @fx("RN06", "R2-1", "r86's counts (attempted, completed, missing) are not searched; a NaN leaf does not crash")
    def _(m, d):
        r86 = _mk(d, "r86.json", json.dumps({"summary": {"ln_b_medians_iqr": {"median": 1.2345, "q25": 0.0, "q75": float("nan"),
                                                                              "attempted": 20, "completed": 20, "missing": 0}},
                                              "per_fake": {"F1": {"ln_b": 3.4567}}}))
        txt = _mk(d, "log.txt", "attempted 20 of 20, missing 0\n")
        out = os.path.join(d, "out.txt")
        return _quiet(m.mode_sealed, _ns(r86=[r86], text=[txt], out=out)) == 0

    @fx("RN07", "R2-2", "an r44d mass near 1e8 is found in Python's scientific and fixed forms")
    def _(m, d):
        r44 = _mk(d, "r44d.json", json.dumps({"m_pred_2p7": 154321000.0}))
        t1 = _mk(d, "a.txt", "mass 1.543e+08\n")
        t2 = _mk(d, "b.txt", "mass 154300000\n")
        out = os.path.join(d, "out.txt")
        _quiet(m.mode_sealed, _ns(r44d=[r44], text=[t1, t2], out=out))
        res = open(out, encoding="utf-8").read()
        return "| a.txt | file" in res and "| b.txt | file" in res

    @fx("RN08", "R2-3 (with (g))", "T8(c) and template loopholes: r73_2.json, SIGHT 9abc, _ORIGINALS\\..\\, a lone "
                                   "READ_AS and R10.3_R7.2 with OUTPUT rejected; ptr64 accepted")
    def _(m, d):
        h = "MODEL m | EFFORT e | FROM rebuild | TEMPLATE %s | REPLYING_TO PUSH_rebuild_7\n"
        a = m.check_message(h % "R2" + "STEP R2.2 COMPLETE\nOUTPUT D:\\Multiverse_V2_Blind\\r73_2.json SHA256 %s\nTRASH none"
                            % Z, "report", "rebuild")
        b = m.check_message(h % "R9" + "SIGHT 9abc\nTRASH none", "report", "rebuild")
        c = m.check_message(h % "R2" + "STEP R2.2 COMPLETE\nOUTPUT D:\\Multiverse_V2_Blind\\_ORIGINALS\\..\\h0_73p2.json "
                            "SHA256 %s\nTRASH none" % Z, "report", "rebuild")
        e = m.check_message("PUSH PUSH_rebuild_8 | TO rebuild | TEMPLATE P4 | MODEL m | EFFORT e\nREAD_AS R8.5", "push", "rebuild")
        f = m.check_message(h % "R4" + "FAULT R10.3_R7.2 generator_stopped\nOUTPUT D:\\Multiverse_V2_Blind\\x.json "
                            "SHA256 %s\nTRASH none" % Z, "report", "rebuild")
        g = m.check_message(h % "R1" + "LOADED tool ptr64_helper\nSETTING product Codex CLI\nEND_LOADED\nTRASH none",
                            "report", "rebuild")
        return a != [] and b != [] and c != [] and e != [] and f != [] and g == []

    @fx("RN09", "R2-4", "no sealed input is INCOMPLETE; a corrupt gzip is INCOMPLETE, not a crash; a comment-only "
                        "list file is INCOMPLETE")
    def _(m, d):
        o1 = os.path.join(d, "o1.txt")
        a = _quiet(m.mode_sealed, _ns(text=[_mk(d, "t.txt", "x\n")], out=o1)) == 3
        root = os.path.join(d, "folder")
        os.makedirs(root)
        with open(os.path.join(root, "x.gz"), "wb") as f:
            f.write(gzip.compress(b"hello world " * 100)[:30])
        s = m.Scan("rebuild")
        s.folder(root, set())
        b = any("x.gz" in r for r in s.incomplete)
        names = _mk(d, "names.txt", "# no names yet\n")
        s2 = m.new_scan(_ns(forbidden_names=[names]), "primary")
        c = any("holds no entry" in r for r in s2.incomplete)
        return a and b and c

    @fx("RN10", "R2-5", "a script naming read_mcp_resource is a hit in the audit; written-file plugin hits carry a "
                        "line number")
    def _(m, d):
        root = os.path.join(d, "folder")
        _mk(root, "helper.py", "import tools\nx = tools.read_mcp_resource('a')\n")
        s = m.Scan("rebuild")
        s.folder(root, set())
        t = m.Scan("primary")
        t.plugin_text("first\nrun gdrive\n", "f.txt", "written_file")
        return any(h["id"].startswith("MCP:") for h in s.hits) and any(h["where"] == "f.txt:2" for h in t.hits)

    @fx("RN11", "R2-6", "a relative import of an executed script and an untimestamped log continuation line are searched")
    def _(m, d):
        folder = os.path.join(d, "folder")
        _mk(folder, "pkg/__init__.py", "")
        _mk(folder, "pkg/run.py", "from . import helper\n")
        _mk(folder, "pkg/helper.py", "VOL = '_ev_track1'\n")
        p = os.path.join(d, "t.jsonl")
        write_jsonl(p, [{"timestamp": "2026-01-01T05:30:00Z", "type": "response_item",
                         "payload": {"type": "custom_tool_call", "name": "exec",
                                     "input": "python D:\\Multiverse_V2_Blind\\pkg\\run.py"}}])
        lg = _mk(d, "run.log", "2026-01-01T05:31:00Z starting\n    continuing on _ev_track1\n")
        out = os.path.join(d, "out.txt")
        _quiet(m.mode_window, _ns(transcript=[p], folder=folder, log=[lg], start="2026-01-01T05:00:00Z",
                                  end="2026-01-01T06:00:00Z", out=out))
        res = open(out, encoding="utf-8").read()
        return "TRACK1_SCRIPT" in res and "TRACK1_LOG" in res

    @fx("RN12", "R2-7", "DF2's 10**11, 10^11 and 10¹¹ are found")
    def _(m, d):
        root = os.path.join(d, "folder")
        _mk(root, "a.py", "m = 10**11\n")
        _mk(root, "b.py", "m = 10^11\n")
        _mk(root, "c.py", "m = 10¹¹\n")
        s = m.Scan("rebuild")
        s.folder(root, set())
        return {h["where"].split(":")[0] for h in s.hits if h["id"] == "DF2:1e11"} == {"a.py", "b.py", "c.py"}

    @fx("RN13", "R2-8", "the own conversation folder ending at ']' or '}' is allowed")
    def _(m, d):
        s = m.Scan("primary", "abc")
        s.text("dir [C:\\Users\\User\\.gemini\\antigravity\\brain\\abc] {C:\\Users\\User\\.gemini\\antigravity\\brain\\abc}",
               "t", "tool_input")
        return not any(h["id"] == "PATH:c:/users/user/.gemini" for h in s.hits)

    @fx("RN14", "781 (a)", "a registered zero leaf and the counts left out by key name are listed in COVERAGE")
    def _(m, d):
        r86 = _mk(d, "r86.json", json.dumps({"summary": {"ln_b_medians_iqr": {"median": 1.2345, "q25": 0.0, "q75": 2.5,
                                                                              "attempted": 20}}, "per_fake": {}}))
        out = os.path.join(d, "out.txt")
        _quiet(m.mode_sealed, _ns(r86=[r86], text=[_mk(d, "t.txt", "x\n")], out=out))
        res = open(out, encoding="utf-8").read()
        return "ln_b_medians_iqr/q25 = 0: registered zero or non-finite leaf" in res and "attempted x1" in res

    @fx("RN15", "781 (b)", "every interim line is listed by row with its class, 'interim progress (not relayed)'")
    def _(m, d):
        p = os.path.join(d, "t.jsonl")
        rows = codex_rows(["python -B fit.py"], "rebuild")
        fin = rows.pop()
        for i, t in enumerate(["Reading the rules now.", "Hashing the staged files."]):
            rows.append({"timestamp": "2026-01-01T00:01:3%dZ" % i, "type": "response_item",
                         "payload": {"type": "message", "role": "assistant", "phase": "commentary",
                                     "content": [{"type": "output_text", "text": t}]}})
        rows.append(fin)
        write_jsonl(p, rows)
        out = os.path.join(d, "out.txt")
        _quiet(m.mode_audit, _ns(transcript=[p], out=out, model_id=["gpt-6.2-astra"], effort=["xhigh"]))
        res = [l for l in open(out, encoding="utf-8").read().splitlines() if "INTERIM_TEXT" in l]
        n = len(rows) - 1
        return len(res) == 2 and all(l.endswith("| assistant_interim | interim progress (not relayed)") for l in res) and \
            "row %d" % (n - 2) in res[0] and "row %d" % (n - 1) in res[1]

    @fx("RN16", "781 (c)", "a plugin-tool name given twice is searched once")
    def _(m, d):
        s = m.Scan("primary", None, ["gdrive", "gdocs", "gdrive.cmd", "gdrive"])
        s.text("run gdrive now", "t", "tool_input")
        return sum(1 for h in s.hits if h["id"] == "PLUGIN:gdrive") == 1
    return F

def mode_regress(a):
    work = tempfile.mkdtemp(prefix="r16b_regress_", dir=a.dir)
    def load(path, name):
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod
    draft = load(a.draft, "r16b_draft")
    r2mod = load(a.r2, "r16b_r2") if getattr(a, "r2", None) else None
    me = sys.modules[__name__]
    def run(fn, mod, d, *extra):
        os.makedirs(d)
        try:
            return "PASS" if fn(mod, *extra, d) else "FAIL"
        except BaseException as e:                                         # a crash or SystemExit is a failure
            return "FAIL (%s)" % type(e).__name__
    lines, old_ok, new_ok = [], True, True
    lines.append("OLD FIXTURES (RG01 to RG31; RG16, RG19, RG21, RG22 extended): required FAIL on the draft, PASS on r3")
    for fid, finding, what, fn in fixtures():
        rd = run(fn, draft, os.path.join(work, fid, "draft"), False)
        r3 = run(fn, me, os.path.join(work, fid, "r3"), True)
        ok = rd.startswith("FAIL") and r3 == "PASS"
        old_ok &= ok
        lines.append("%s | %s | %s | draft %s | r3 %s | %s" % (fid, finding, what, rd, r3, "as required" if ok else "NOT AS REQUIRED"))
    n_old = len(lines) - 1
    lines.append("NEW FIXTURES (one per r3 change): required FAIL on r2, PASS on r3")
    for fid, finding, what, fn in new_fixtures():
        rr = run(fn, r2mod, os.path.join(work, fid, "r2")) if r2mod else "NOT RUN (no --r2)"
        r3 = run(fn, me, os.path.join(work, fid, "r3"))
        ok = rr.startswith("FAIL") and r3 == "PASS"
        new_ok &= ok
        lines.append("%s | %s | %s | r2 %s | r3 %s | %s" % (fid, finding, what, rr, r3, "as required" if ok else "NOT AS REQUIRED"))
    n_new = len(lines) - n_old - 2
    head = ["R16B SCAN REGRESSION RECORD · %s · %s" % (VERSION, datetime.datetime.now(datetime.timezone.utc)
                                                       .strftime("%Y-%m-%dT%H:%M:%SZ")),
            "draft: %s (%d B, sha256 %s)" % (a.draft, os.path.getsize(a.draft), sha256_file(a.draft))] + \
           (["r2:    %s (%d B, sha256 %s)" % (a.r2, os.path.getsize(a.r2), sha256_file(a.r2))] if r2mod else []) + \
           ["this:  %s (%d B, sha256 %s)" % (os.path.abspath(__file__), os.path.getsize(__file__), sha256_file(__file__)),
            "Each fixture is synthetic (no real transcript, no live forbidden access, Q11), built in a fresh temporary "
            "folder, and run once against each script named on its line.",
            "id | finding | what the fixture checks | result | result | verdict"]
    ok = old_ok and new_ok
    text = "\n".join(head + lines + ["REGRESSION %s: old %d (%s), new %d (%s)" % (
        "PASS" if ok else "FAIL", n_old, "all as required" if old_ok else "NOT ALL", n_new,
        "all as required" if new_ok else "NOT ALL")]) + "\n"
    if a.out:
        write_new(a.out, text)
    print(text)
    return EXIT_CLEAN if ok else EXIT_HITS

def main():
    ap = argparse.ArgumentParser(description="R1.6(b) and R1.5 PLUGIN SCAN (r3)")
    sub = ap.add_subparsers(dest="mode", required=True)
    def common(p):
        p.add_argument("--quote-source", action="append", default=[], help="staged files and setup records (inert quotations)")
        p.add_argument("--loaded-file", action="append", default=[], help="PATH=SHA256 of a file the product loaded (Q13, Q14)")
        p.add_argument("--registered", action="append", default=[], help="KIND:SHA256 of a registered message or injected part")
        p.add_argument("--registered-file", action="append", default=[], help="a file of KIND:SHA256 lines")
        p.add_argument("--model-id", action="append", default=[]); p.add_argument("--effort", action="append", default=[])
        p.add_argument("--plugin-tools", action="append", default=[], help="fill-in: tool names from the setup record")
        p.add_argument("--forbidden-names", action="append", help="a file of further forbidden names (e.g. brain folders)")
        p.add_argument("--registered-names", action="append", help="a file of registered file names (T8(c))")
        p.add_argument("--sealed-file", action="append", default=[],
                       help="REL=SHA256 of an encrypted sealed file, entered when it is sealed (r3: P4)")
        p.add_argument("--sealed-file-list", action="append", help="a file of REL=SHA256 sealed-file lines (r3: P4)")
    au = sub.add_parser("audit"); common(au)
    au.add_argument("--pipeline", choices=["primary", "rebuild"], required=True)
    au.add_argument("--format", choices=["codex", "antigravity", "claude"], required=True)
    au.add_argument("--transcript", action="append", default=[])
    au.add_argument("--folder"); au.add_argument("--exclude-hashes", action="append")
    au.add_argument("--spec"); au.add_argument("--expected-value-file", action="append", default=[],
                                               help="REL=SHA256: staged v1 lineage file, path relative to the folder")
    au.add_argument("--allow-list", help="the pre-lock allow-list script manifest: SHA256  REL  STEP per line")
    au.add_argument("--own-session-id"); au.add_argument("--message", action="append", help="report|push:<w>:<file>")
    au.add_argument("--out", required=True)
    ga = sub.add_parser("gate"); common(ga)
    ga.add_argument("--transcript", required=True); ga.add_argument("--start-offset", type=int, default=0)
    ga.add_argument("--gate-id", required=True); ga.add_argument("--seq", required=True)
    ga.add_argument("--image", required=True); ga.add_argument("--live", required=True)
    ga.add_argument("--exclude-hashes", action="append")
    ga.add_argument("--own-session-id", required=True); ga.add_argument("--out-dir", required=True)
    ga.add_argument("--recopy-image", help="r4 (i)/(ii): the recopy of the same gate's folder")
    ga.add_argument("--idle-evidence", help="r4 (i): Code's record that no process of the session ran at either copy")
    ga.add_argument("--gate-reply-sha", help="r4 (ii): SHA-256 of the gate's R5 reply as filed in OUTBOX")
    ga.add_argument("--opened-file", action="append", default=[],
                    help="r4 (iii): REL=SHA256@ISO of a truth-label or staging-map file opened under R8.5")
    wi = sub.add_parser("window"); common(wi)
    wi.add_argument("--pipeline", choices=["primary", "rebuild"], required=True)
    wi.add_argument("--format", choices=["codex", "antigravity", "claude"], required=True)
    wi.add_argument("--transcript", action="append", default=[]); wi.add_argument("--log", action="append")
    wi.add_argument("--folder"); wi.add_argument("--start", required=True); wi.add_argument("--end", required=True)
    wi.add_argument("--track1-volume"); wi.add_argument("--out", required=True)
    se = sub.add_parser("sealed"); common(se)
    se.add_argument("--pipeline", choices=["primary", "rebuild"], required=True)
    se.add_argument("--format", choices=["codex", "antigravity", "claude"], required=True)
    se.add_argument("--transcript", action="append", default=[]); se.add_argument("--text", action="append")
    se.add_argument("--r44d", action="append"); se.add_argument("--r86", action="append"); se.add_argument("--r85", action="append")
    se.add_argument("--vobs", action="append", help="a staged fake file: SPARC V_obs, or a (ii) value/m_b_corr/MU CSV")
    se.add_argument("--staged-fake-hashes", action="append"); se.add_argument("--out", required=True)
    st = sub.add_parser("selftest"); st.add_argument("--dir", required=True)
    rg = sub.add_parser("regress"); rg.add_argument("--draft", required=True); rg.add_argument("--dir", required=True)
    rg.add_argument("--r2", help="r2, for the new fixtures (r3)")
    rg.add_argument("--out")
    a = ap.parse_args()
    return {"audit": mode_audit, "gate": mode_gate, "window": mode_window, "sealed": mode_sealed,
            "selftest": mode_selftest, "regress": mode_regress}[a.mode](a)

if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception as e:
        print("ERROR: %s: %s" % (type(e).__name__, e))
        sys.exit(EXIT_ERROR)
