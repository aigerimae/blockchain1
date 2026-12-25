"""Blocks, proof-of-work mining, chain validation, and JSON storage."""
from __future__ import annotations

import json
import time
from dataclasses import asdict, dataclass
from pathlib import Path

from hash_utils import sha256_hash
from merkle import merkle_root

DEFAULT_CHAIN_FILE = Path("blockchain.json")


@dataclass
class Block:
    index: int
    timestamp: float
    transactions: list[str]
    previous_hash: str
    merkle_root: str
    nonce: int = 0
    hash: str = ""

    def calculate_hash(self) -> str:
        """Hash the block's contents, excluding its stored hash."""
        payload = {
            "index": self.index,
            "timestamp": self.timestamp,
            "transactions": self.transactions,
            "previous_hash": self.previous_hash,
            "merkle_root": self.merkle_root,
            "nonce": self.nonce,
        }
        serialized = json.dumps(payload, sort_keys=True, separators=(",", ":"))
        return sha256_hash(serialized)

    def mine(self, difficulty: int = 3) -> str:
        """Find a nonce producing a hash with `difficulty` leading zeroes."""
        if difficulty < 1 or difficulty > 6:
            raise ValueError("Difficulty must be between 1 and 6.")
        target = "0" * difficulty
        while True:
            candidate = self.calculate_hash()
            if candidate.startswith(target):
                self.hash = candidate
                return candidate
            self.nonce += 1


class Blockchain:
    def __init__(self, difficulty: int = 3):
        self.difficulty = difficulty
        self.chain: list[Block] = [self._create_genesis_block()]

    def _create_genesis_block(self) -> Block:
        block = Block(
            index=0,
            timestamp=time.time(),
            transactions=["Genesis block"],
            previous_hash="0",
            merkle_root=merkle_root(["Genesis block"]),
        )
        block.hash = block.calculate_hash()
        return block

    def add_block(self, transactions: list[str]) -> Block:
        if not transactions:
            raise ValueError("A block must contain at least one transaction.")
        previous = self.chain[-1]
        block = Block(
            index=len(self.chain),
            timestamp=time.time(),
            transactions=transactions,
            previous_hash=previous.hash,
            merkle_root=merkle_root(transactions),
        )
        block.mine(self.difficulty)
        self.chain.append(block)
        return block

    def is_valid(self) -> bool:
        for index, block in enumerate(self.chain):
            if block.merkle_root != merkle_root(block.transactions):
                return False
            if block.hash != block.calculate_hash():
                return False
            if index == 0:
                if block.previous_hash != "0":
                    return False
            else:
                previous = self.chain[index - 1]
                if block.previous_hash != previous.hash:
                    return False
                if not block.hash.startswith("0" * self.difficulty):
                    return False
        return True

    def save(self, filename: str | Path = DEFAULT_CHAIN_FILE) -> None:
        path = Path(filename)
        data = {
            "difficulty": self.difficulty,
            "chain": [asdict(block) for block in self.chain],
        }
        path.write_text(json.dumps(data, indent=4), encoding="utf-8")

    @classmethod
    def load(cls, filename: str | Path = DEFAULT_CHAIN_FILE) -> "Blockchain":
        path = Path(filename)
        data = json.loads(path.read_text(encoding="utf-8"))
        blockchain = cls(difficulty=data["difficulty"])
        blockchain.chain = [Block(**item) for item in data["chain"]]
        return blockchain


if __name__ == "__main__":
    demo = Blockchain(difficulty=2)
    mined = demo.add_block(["Alice -> Bob: 10", "Bob -> Charlie: 4"])
    demo.save()
    print("Mined block:", mined.hash)
    print("Saved to blockchain.json")
    print("Chain valid:", demo.is_valid())
