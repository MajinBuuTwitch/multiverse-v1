# Combine the rebuild's evidence parts B, N and U into R16_EVIDENCE_rebuild.txt (PLANNER_PUSH_133: B and N in one file).
# Part B's B3 block was written by r16_rulings.py with the primary's stage A/A2 lines fixed in the code; those exact
# lines (Code's own text, matched by their known starts) are replaced by the rebuild's own facts. Nothing else in the
# parts is read or changed. Prints counts only.
import sys
B, N, U, OUT = sys.argv[1:5]
PRIMARY_BLOCK_STARTS = ("  stage A: primary's R8.2 analysis", "    stage A analysis frozen (R8.2 COMPLETE, R_26)",
                        "    PUSH_primary_40 (P4, READ_AS R8.5", "  stage A2: primary's analysis and freeze R_42",
                        "    at the opening (both frozen: primary f6bd062ad6a1640a", "    primary (both frozen)'; delivered as PUSH_primary_56",
                        "    'both freezes intact and set before the 21:25:32Z opening'.",
                        "  R_26.txt file time", "  R_42.txt file time", "  R_28.txt file time", "  R_44.txt file time")
REBUILD_BLOCK = [
    "  [rebuild facts, from Code's STATUS_LOG and the rebuild's INBOX/OUTBOX file times]",
    "  stage A: the encrypted primary-named maps and truth labels (.csv.enc) were staged earlier by PUSH_rebuild_31",
    "    (2026-11-30 12:34:50Z, READ_AS R8.2); the rebuild's stage A analysis and freeze reply R_38 (REPLYING_TO",
    "    PUSH_rebuild_40, file 13:37:56Z); STATUS_LOG 13:38:17Z 'CODE opened primary's stage A truth labels for rebuild",
    "    (both frozen)'; the plaintext delivered by PUSH_rebuild_41 (P4, READ_AS R8.5, 13:38:17Z); scoring after it",
    "    (PUSH_rebuild_42, 13:42:46Z).",
    "  stage A2: encrypted copies staged by PUSH_rebuild_66 (20:58:19Z, READ_AS R8.2); analysis and freeze reply R_68",
    "    (21:23:50Z); opening PUSH_rebuild_67 (P4, READ_AS R8.5, 21:25:32Z); CODE_REPORT_048 (21:32:23Z): 'both freezes",
    "    intact and set before the 21:25:32Z opening'.",
]
lines = open(B, encoding="utf-8").read().split("\n")
out, replaced, inserted = [], 0, False
for ln in lines:
    if ln.startswith(PRIMARY_BLOCK_STARTS):
        replaced += 1
        if not inserted:
            out.extend(REBUILD_BLOCK); inserted = True
        continue
    out.append(ln)
body = "\n".join(out).rstrip("\n") + "\n\n" + open(N, encoding="utf-8").read().rstrip("\n") + "\n\n" + open(U, encoding="utf-8").read()
hdr = ("R16_EVIDENCE_rebuild · FOR THE PLANNER (PLANNER_PUSH_131 B, 132 N, 133 rebuild) · parts B, N and U in one file;\n"
       "written by r16_rulings.py, r16_evidence2_rb.py and r16_evidence_u.py, combined by r16_combine_rb.py; not read by Code.\n\n")
with open(OUT, "x", encoding="utf-8", newline="\n") as f:
    f.write(hdr + body)
print("primary-specific B3 lines replaced:", replaced, "| total lines:", (hdr + body).count("\n"))
