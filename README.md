# Mini Blockchain: SHA-256, Merkle Tree and Proof of Work

A small educational Python project demonstrating:
- SHA-256 hashing (64 hexadecimal characters).
- Merkle root calculation using the shared function in `hash_utils.py`.
- Blocks linked by previous hashes.
- Proof-of-work mining with a configurable difficulty.
- JSON save/load and blockchain validation.
- A console menu.

## Requirements
- Python 3.10 or newer
- No third-party packages (standard library only)

## Run
```bash
python3 main.py
```

## Run tests
From the project root:
```bash
python3 -m unittest discover -s tests -v
```

## SHA-256 check
```bash
python3 hash_utils.py
```
For input `abc`, the expected digest is:
`ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad`

## Suggested Git commit sequence
```bash
git add hash_utils.py
git commit -m "Implement SHA-256 hash function"

git add merkle.py
git commit -m "Implement Merkle tree using shared SHA-256"

git add block.py
git commit -m "Add blocks, proof of work and JSON storage"

git add main.py
git commit -m "Add console menu"

git add tests README.md REPORT.md
git commit -m "Add tests and project documentation"
```

## Notes
This is a learning demo, not a production cryptocurrency. The genesis block is not mined; later blocks use proof of work. Odd Merkle-tree levels duplicate the final hash. The difficulty is measured as the number of leading zeroes in the hexadecimal block hash.
