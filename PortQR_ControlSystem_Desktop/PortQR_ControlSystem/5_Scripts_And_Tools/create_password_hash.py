import hashlib, os, sys
if len(sys.argv) != 2:
    raise SystemExit('Usage: py -3.14 create_password_hash.py "StrongPassword123!"')
password = sys.argv[1]
if len(password) < 12:
    raise SystemExit("Password must contain at least 12 characters.")
salt = os.urandom(16)
digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 310_000)
print(f"pbkdf2_sha256$310000${salt.hex()}${digest.hex()}")
