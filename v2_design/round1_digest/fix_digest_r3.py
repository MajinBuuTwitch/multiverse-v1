# ROUND1_RESULTS_DIGEST_r3.txt (PLANNER_PUSH_142 item 3; Argon 957 note 3): r2 with ONE change, the free_B label in section 5,
# and the header line naming the revision. Nothing else changes.
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
old = "free_B variants (cloud ratio, a0 scale):"
new = ("free_B variants (first number: the stars' and gas Plummer radii, 0.5 = halved 10/25 kpc, 1.0 = 20/50 kpc, 2.0 = doubled "
       "40/100 kpc, R7.5(c); second: the cloud ratio, 5.36, or 0.0 = no cloud):")
assert s.count(old) == 1
s = s.replace(old, new)
first, rest = s.split("\n", 1)
first = first.replace(" · REVISION r2 (PLANNER_PUSH_139: section 7 from the R9.1 opening)",
                      " · REVISION r3 (PLANNER_PUSH_142: section 5's free_B label corrected, Argon 957 note 3; r2's section 7 from the R9.1 opening kept)")
with open(dst, "x", encoding="utf-8", newline="\n") as f:
    f.write(first + "\n" + rest)
print("ok")
