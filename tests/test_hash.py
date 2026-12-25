import unittest
from hash_utils import sha256_hash


class TestSHA256(unittest.TestCase):
    def test_abc(self):
        self.assertEqual(
            sha256_hash("abc"),
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
        )

    def test_digest_length(self):
        self.assertEqual(len(sha256_hash("hello")), 64)


if __name__ == "__main__":
    unittest.main()
