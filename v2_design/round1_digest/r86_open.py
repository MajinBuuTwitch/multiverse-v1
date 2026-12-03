# R9.1 opening of R8.6's sealed fake-results files (PLANNER_PUSH_139 item 1; rulebook r9: "at R9.1, decrypting the
# sealed files" is Primary Multiverse Code's; R8.5 THE TOOL AND KEYS: cryptography 50.0.1, HPKE RFC 9180 base mode,
# X25519 / HKDF-SHA256 / AES-256-GCM, info=None). The private key is read in place and never copied, printed or
# written anywhere. Each sealed file is checked against its recorded SHA-256 first. Plaintexts are written (never
# overwriting) to the release repo's v2_design/round1_digest/r86_opened/. Prints names, sizes and hashes only.
import hashlib, os, sys
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives import hpke
KEY = r"D:\Multiverse_V2\00_design\keys\MV2_R85_SEAL_PRIVATE_X25519.pem"
OUT = r"D:\MULTIVERSE_RELEASE\v2_design\round1_digest\r86_opened"
FILES = [  # (sealed file, the SHA-256 prefix recorded for it, where that record is)
    (r"D:\Multiverse_V2_Primary\sealed\r86_fake_results_sealed_A_primary.json.enc", "89867327", "R82_COMBINE_RECORD.txt"),
    (r"D:\Multiverse_V2_Primary\sealed\r86_fake_results_sealed_A2_primary.json.enc", "85aa4991", "logs\\r82_stage_a2_scoring_log.json"),
    (r"D:\Multiverse_V2_Blind\r86_fake_results_sealed_A_rebuild.json.enc", "287a9ffa", "R82_COMBINE_RECORD.txt"),
    (r"D:\Multiverse_V2_Blind\r86_fake_results_sealed_A2_rebuild.json.enc", "71953ef7", "its .sha256 sidecar and prior_records copy"),
]
sha = lambda b: hashlib.sha256(b).hexdigest()
suite = hpke.Suite(hpke.KEM.X25519, hpke.KDF.HKDF_SHA256, hpke.AEAD.AES_256_GCM)
with open(KEY, "rb") as f:
    priv = serialization.load_pem_private_key(f.read(), password=None)
os.makedirs(OUT, exist_ok=True)
for path, rec, where in FILES:
    sealed = open(path, "rb").read()
    h = sha(sealed)
    if not h.startswith(rec):
        sys.exit("STOP: %s hashes %s, not the recorded %s... (%s)" % (os.path.basename(path), h[:16], rec, where))
    pt = suite.decrypt(sealed, priv, info=None)
    if len(pt) + 48 != len(sealed):
        sys.exit("STOP: length rule broken for %s" % os.path.basename(path))
    name = os.path.basename(path)[:-4]
    dst = os.path.join(OUT, name)
    with open(dst, "xb") as f:
        f.write(pt)
    print("opened %s | sealed %d B sha256 %s (record %s: %s...) | plaintext %s %d B sha256 %s" % (
        os.path.basename(path), len(sealed), h, where, rec, name, len(pt), sha(pt)))
del priv
