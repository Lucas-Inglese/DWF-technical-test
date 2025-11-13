from part_1_hash_table.hash_table import HashTable


def run_tests():
    print("starting tests...")

    # small table to force collisions, easier to see if something breaks
    ht = HashTable(5)

    # --- simple inserts ---
    ht.insert("A", 1)
    ht.insert("B", 2)

    assert ht.get("A") == 1
    assert ht.get("B") == 2
    print("ok test1")

    # list order check
    assert ht.get_first() == ("A", 1)
    assert ht.get_last() == ("B", 2)

    # --- update ---
    ht.insert("A", 99)
    assert ht.get("A") == 99
    # updated A should now be at the end
    assert ht.get_last() == ("A", 99)
    print("ok update")

    # --- collisions/probing ---
    # these three tend to collide in tiny tables BUT not guaranteed
    stuff = ["X1", "X2", "X3"]
    for i, w in enumerate(stuff):
        ht.insert(w, i)

    for i, w in enumerate(stuff):
        assert ht.get(w) == i

    print("probing ok")

    # --- removal tests ---
    # at this point the list order is something like:
    # B -> A -> X1 -> X2 -> X3 (X3 last)

    # remove head
    fk, _ = ht.get_first()
    ht.remove(fk)
    assert ht.get(fk) is None
    print("removed head ok")

    # remove tail
    lk, _ = ht.get_last()
    ht.remove(lk)
    assert ht.get(lk) is None
    print("removed tail ok")

    # remove middle (A should still exist)
    mk = "A"
    ht.remove(mk)
    assert ht.get(mk) is None
    print("removed middle ok")

    # --- reinsert after deletion ---
    ht.insert("NEW", 123)
    assert ht.get("NEW") == 123
    print("reinsert ok")

    # sanity check
    if ht.get_first() is None or ht.get_last() is None:
        raise Exception("first/last broken")

    print("all good")


if __name__ == "__main__":
    run_tests()