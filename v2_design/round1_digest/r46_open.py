# R9.1 opening of R4.6's differences logs (PLANNER_PUSH_143 item 1; R4.6 keeps them "sealed until R9.1"). Same tool as r86_open.py
# (cryptography 50.0.1 HPKE, X25519/HKDF-SHA256/AES-256-GCM, info=None). The private key is read in place and never copied, printed or
# written. Each sealed file must equal the hash recorded in session_opening\CHANNEL_LOG.txt (lines 556 and 571). Plaintexts go, never
# overwriting, to v2_design/round1_digest/r9_1_opened/. Prints names, sizes and hashes only.
import hashlib, os, sys
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives import hpke
KEY = r"D:\Multiverse_V2\00_design\keys\MV2_R85_SEAL_PRIVATE_X25519.pem"
OUT = r"D:\MULTIVERSE_RELEASE\v2_design\round1_digest\r9_1_opened"
FILES = [(r"D:\Multiverse_V2\00_design\r46\r46_differences_log.json.enc", "4ec2505f"),
         (r"D:\Multiverse_V2\00_design\r46\r46_differences_log_isolated.json.enc", "37b607fd")]
sha = lambda b: hashlib.sha256(b).hexdigest()
for p, rec in FILES:
    if not sha(open(p, "rb").read()).startswith(rec):
        sys.exit("STOP: %s does not equal its record %s..." % (os.path.basename(p), rec))
suite = hpke.Suite(hpke.KEM.X25519, hpke.KDF.HKDF_SHA256, hpke.AEAD.AES_256_GCM)
with open(KEY, "rb") as f:
    priv = serialization.load_pem_private_key(f.read(), password=None)
for p, rec in FILES:
    sealed = open(p, "rb").read()
    pt = suite.decrypt(sealed, priv, info=None)
    if len(pt) + 48 != len(sealed):
        sys.exit("STOP: length rule broken for %s" % os.path.basename(p))
    name = os.path.basename(p)[:-4]
    with open(os.path.join(OUT, name), "xb") as f:
        f.write(pt)
    print("opened %s | sealed %d B sha256 %s (record %s...) | plaintext %d B sha256 %s" % (os.path.basename(p), len(sealed), sha(sealed), rec, len(pt), sha(pt)))
del priv
