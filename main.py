"""Console interface for the SHA-256 / Merkle / blockchain demo."""
from block import Blockchain
from hash_utils import sha256_hash
from merkle import merkle_root

CHAIN_FILE = "blockchain.json"


def show_menu() -> None:
    print("\n=== MINI BLOCKCHAIN ===")
    print("1. Calculate SHA-256")
    print("2. Calculate Merkle root")
    print("3. Add and mine a block")
    print("4. Show blockchain")
    print("5. Validate blockchain")
    print("6. Save blockchain")
    print("7. Load blockchain")
    print("0. Exit")


def main() -> None:
    blockchain = Blockchain(difficulty=3)

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            text = input("Enter text: ")
            digest = sha256_hash(text)
            print("SHA-256:", digest)
            print("Length:", len(digest))

        elif choice == "2":
            raw = input("Enter transactions separated by |: ")
            transactions = [item.strip() for item in raw.split("|") if item.strip()]
            print("Merkle root:", merkle_root(transactions))

        elif choice == "3":
            raw = input("Enter transactions separated by |: ")
            transactions = [item.strip() for item in raw.split("|") if item.strip()]
            try:
                block = blockchain.add_block(transactions)
                print(f"Block #{block.index} mined!")
                print("Nonce:", block.nonce)
                print("Hash:", block.hash)
            except ValueError as error:
                print("Error:", error)

        elif choice == "4":
            for block in blockchain.chain:
                print(f"\nBlock #{block.index}")
                print("Timestamp:", block.timestamp)
                print("Transactions:", block.transactions)
                print("Merkle root:", block.merkle_root)
                print("Previous hash:", block.previous_hash)
                print("Nonce:", block.nonce)
                print("Hash:", block.hash)

        elif choice == "5":
            print("Blockchain valid:", blockchain.is_valid())

        elif choice == "6":
            blockchain.save(CHAIN_FILE)
            print(f"Saved to {CHAIN_FILE}")

        elif choice == "7":
            try:
                blockchain = Blockchain.load(CHAIN_FILE)
                print(f"Loaded {len(blockchain.chain)} blocks.")
                print("Blockchain valid:", blockchain.is_valid())
            except (OSError, ValueError, KeyError, TypeError) as error:
                print("Could not load blockchain:", error)

        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
