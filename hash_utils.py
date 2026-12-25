"""SHA-256 helpers."""
import hashlib


def sha256_hash(text: str) -> str:
    """Return the SHA-256 digest of text as 64 lowercase hex characters."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


if __name__ == "__main__":
    test = sha256_hash("abc")
    expected = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    print(test)
    print(f"Length: {len(test)}")
    assert test == expected
    print("SHA-256 test passed!")
