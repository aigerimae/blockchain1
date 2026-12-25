"""Merkle tree implementation using the shared SHA-256 function."""
from hash_utils import sha256_hash


def merkle_root(transactions: list[str]) -> str:
    """Calculate a Merkle root from a list of transaction strings."""
    if not transactions:
        return sha256_hash("")

    level = [sha256_hash(item) for item in transactions]

    while len(level) > 1:
        if len(level) % 2 == 1:
            level.append(level[-1])

        next_level = []
        for index in range(0, len(level), 2):
            combined = level[index] + level[index + 1]
            next_level.append(sha256_hash(combined))
        level = next_level

    return level[0]


if __name__ == "__main__":
    sample = ["Alice pays Bob 10", "Bob pays Charlie 5", "Charlie pays Dana 2"]
    print("Merkle root:", merkle_root(sample))
