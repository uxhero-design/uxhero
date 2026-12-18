import unittest

from otp import CODE_TTL_SECONDS, MAX_ATTEMPTS, CodeStore, new_code

EMAIL = "student@example.com"  # fictional


def other(code: str) -> str:
    return "000000" if code != "000000" else "111111"


class OneTimeCode(unittest.TestCase):
    def test_code_is_six_digits(self):
        for _ in range(200):
            code = new_code()
            self.assertEqual(len(code), 6)
            self.assertTrue(code.isdigit())

    def test_right_code_logs_in_once(self):
        store = CodeStore()
        code = store.start(EMAIL, now=0)
        self.assertEqual(store.verify(EMAIL, code, now=5), "ok")
        self.assertEqual(store.verify(EMAIL, code, now=6), "none")

    def test_email_case_and_spaces_do_not_matter(self):
        store = CodeStore()
        code = store.start(" Student@Example.com", now=0)
        self.assertEqual(store.verify(EMAIL, f" {code} ", now=1), "ok")

    def test_wrong_code(self):
        store = CodeStore()
        code = store.start(EMAIL, now=0)
        self.assertEqual(store.verify(EMAIL, other(code), now=1), "wrong")
        self.assertEqual(store.verify(EMAIL, code, now=2), "ok")

    def test_code_expires(self):
        store = CodeStore()
        code = store.start(EMAIL, now=0)
        self.assertEqual(store.verify(EMAIL, code, now=CODE_TTL_SECONDS), "expired")
        self.assertEqual(store.verify(EMAIL, code, now=CODE_TTL_SECONDS + 1), "none")

    def test_locked_after_too_many_attempts(self):
        store = CodeStore()
        code = store.start(EMAIL, now=0)
        for _ in range(MAX_ATTEMPTS):
            self.assertEqual(store.verify(EMAIL, other(code), now=1), "wrong")
        self.assertEqual(store.verify(EMAIL, code, now=2), "locked")

    def test_new_code_replaces_old(self):
        store = CodeStore()
        first = store.start(EMAIL, now=0)
        second = store.start(EMAIL, now=10)
        if first != second:
            self.assertEqual(store.verify(EMAIL, first, now=11), "wrong")
        self.assertEqual(store.verify(EMAIL, second, now=12), "ok")

    def test_no_code_requested(self):
        self.assertEqual(CodeStore().verify(EMAIL, "123456", now=0), "none")


if __name__ == "__main__":
    unittest.main()
