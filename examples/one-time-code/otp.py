"""A one-time login code: 6 digits, expiry, an attempt limit, single use.

A teaching example. Standard library only. Not production code.
"""
import hashlib
import hmac
import secrets

CODE_TTL_SECONDS = 10 * 60
MAX_ATTEMPTS = 5


def new_code() -> str:
    """A random 6-digit code, with leading zeros kept."""
    return f"{secrets.randbelow(1_000_000):06d}"


def normalise_email(email: str) -> str:
    return email.strip().lower()


def code_hash(email: str, code: str, salt: bytes) -> str:
    return hashlib.sha256(salt + normalise_email(email).encode() + b":" + code.encode()).hexdigest()


class CodeStore:
    """Codes in memory. `now` is a number of seconds, given by the caller."""

    def __init__(self) -> None:
        self._codes: dict[str, dict] = {}

    def start(self, email: str, now: float) -> str:
        """Makes a code for the email and returns it, to be sent by email. Replaces an older code."""
        code, salt = new_code(), secrets.token_bytes(16)
        self._codes[normalise_email(email)] = {
            "hash": code_hash(email, code, salt),
            "salt": salt,
            "expires": now + CODE_TTL_SECONDS,
            "attempts": 0,
        }
        return code

    def verify(self, email: str, code: str, now: float) -> str:
        """'ok', 'wrong', 'expired', 'locked' or 'none' (no code was requested)."""
        key = normalise_email(email)
        entry = self._codes.get(key)
        if entry is None:
            return "none"
        if now >= entry["expires"]:
            del self._codes[key]
            return "expired"
        if entry["attempts"] >= MAX_ATTEMPTS:
            return "locked"
        if hmac.compare_digest(entry["hash"], code_hash(email, code.strip(), entry["salt"])):
            del self._codes[key]  # a code works once
            return "ok"
        entry["attempts"] += 1
        return "wrong"


if __name__ == "__main__":
    store = CodeStore()
    code = store.start("student@example.com", now=0)  # a fictional address
    print("code sent:", code)
    print("wrong code:", store.verify("student@example.com", "000000" if code != "000000" else "111111", now=30))
    print("right code:", store.verify("Student@Example.com ", code, now=60))
    print("same code again:", store.verify("student@example.com", code, now=90))
