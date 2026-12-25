import unittest
from merkle import merkle_root
from hash_utils import sha256_hash


class TestMerkle(unittest.TestCase):
    def test_empty_list(self):
        self.assertEqual(merkle_root([]), sha256_hash(""))

    def test_one_transaction(self):
        self.assertEqual(merkle_root(["hello"]), sha256_hash("hello"))

    def test_root_is_64_chars(self):
        self.assertEqual(len(merkle_root(["a", "b", "c"])), 64)


if __name__ == "__main__":
    unittest.main()
