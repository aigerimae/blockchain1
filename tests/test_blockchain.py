import tempfile
import unittest
from pathlib import Path

from block import Blockchain


class TestBlockchain(unittest.TestCase):
    def test_mine_and_validate(self):
        chain = Blockchain(difficulty=1)
        chain.add_block(["Alice -> Bob: 10"])
        self.assertTrue(chain.is_valid())

    def test_save_and_load(self):
        chain = Blockchain(difficulty=1)
        chain.add_block(["A -> B: 1"])
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "chain.json"
            chain.save(path)
            loaded = Blockchain.load(path)
            self.assertTrue(loaded.is_valid())
            self.assertEqual(len(loaded.chain), 2)

    def test_detect_tampering(self):
        chain = Blockchain(difficulty=1)
        chain.add_block(["A -> B: 1"])
        chain.chain[1].transactions[0] = "A -> B: 999"
        self.assertFalse(chain.is_valid())


if __name__ == "__main__":
    unittest.main()
