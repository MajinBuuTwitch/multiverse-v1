# R9.1 opening of the remaining sealed files R9.1 lists (PLANNER_PUSH_140 item 2): every r44d_aqual_sealed_<w>_<seq>.json.enc
# (R3.5) and every r85_predictions_sealed_<s>_<w>.json.enc that exists (R8.5; stage A and A2 only: no stage B file was ever
# written). Same tool as r86_open.py (cryptography 50.0.1 HPKE, X25519/HKDF-SHA256/AES-256-GCM, info=None). The private key
# is read in place and never copied, printed or written. Each sealed file must equal the hash in its own .sha256 sidecar
# record. Plaintexts go (never overwriting) to v2_design/round1_digest/r9_1_opened/. Prints names, sizes and hashes only.
import glob, hashlib, os, re, sys
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives import hpke
KEY = r"D:\Multiverse_V2\00_design\keys\MV2_R85_SEAL_PRIVATE_X25519.pem"
OUT = r"D:\MULTIVERSE_RELEASE\v2_design\round1_digest\r9_1_opened"
FILES = sorted(glob.glob(r"D:\Multiverse_V2_Primary\sealed\r44d_aqual_sealed_primary_*.json.enc") +
               glob.glob(r"D:\Multiverse_V2_Blind\r44d_aqual_sealed_rebuild_*.json.enc") +
               glob.glob(r"D:\Multiverse_V2_Primary\sealed\r85_predictions_sealed_*_primary.json.enc") +
               glob.glob(r"D:\Multiverse_V2_Blind\r85_predictions_sealed_*_rebuild*.json.enc"))
sha = lambda b: hashlib.sha256(b).hexdigest()
suite = hpke.Suite(hpke.KEM.X25519, hpke.KDF.HKDF_SHA256, hpke.AEAD.AES_256_GCM)
for path in FILES:                                   # check every record before opening anything
    side = path + ".sha256"
    rec = re.search(r"\b[0-9a-f]{64}\b", open(side, encoding="utf-8").read()).group(0) if os.path.isfile(side) else None
    if rec != sha(open(path, "rb").read()):
        sys.exit("STOP: %s does not equal its sidecar record (%s)" % (os.path.basename(path), rec))
with open(KEY, "rb") as f:
    priv = serialization.load_pem_private_key(f.read(), password=None)
os.makedirs(OUT, exist_ok=True)
for path in FILES:
    sealed = open(path, "rb").read()
    pt = suite.decrypt(sealed, priv, info=None)
    if len(pt) + 48 != len(sealed):
        sys.exit("STOP: length rule broken for %s" % os.path.basename(path))
    name = os.path.basename(path)[:-4]
    with open(os.path.join(OUT, name), "xb") as f:
        f.write(pt)
    print("opened %s | sealed %d B sha256 %s (= sidecar record) | plaintext %d B sha256 %s" % (os.path.basename(path), len(sealed), sha(sealed), len(pt), sha(pt)))
del priv
print("files opened: %d" % len(FILES))
