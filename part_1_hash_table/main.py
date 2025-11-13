import re
from hash_table import HashTable


def load_words_from_gutenberg(path):
    """Load and clean words from a .txt file."""
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    text = text.lower()
    words = re.findall(r"[a-z]+", text)
    return words


def main():
    # Load the file. Not doing too much error handling here.
    try:
        words = load_words_from_gutenberg("gutenberg.txt")
    except FileNotFoundError:
        print("Could not find gutenberg.txt")
        return

    print(f"Loaded {len(words)} words from the file.")

    # Keeping the load factor low. Double size works fine here.
    table_size = len(words) * 2
    ht = HashTable(table_size)

    print("Inserting words into the table...")
    for i, w in enumerate(words):
        ht.insert(w, i)

    # Quick checks
    first = ht.get_first()
    last = ht.get_last()

    print("First inserted:", first)
    print("Last inserted:", last)

    # Example lookup
    print("Value for 'the':", ht.get("the"))


if __name__ == "__main__":
    main()