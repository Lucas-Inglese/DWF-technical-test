from dataclasses import dataclass


@dataclass
class Entry:
    key: str
    value: int
    node: object


@dataclass
class Node:
    entry: Entry
    prev: 'Node' = None
    next: 'Node' = None


class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size
        self.deleted = object()

        self.head = None
        self.tail = None

    def _hash(self, key):
        """Return the array index for a given key by hashing it and applying modulo table size."""
        return hash(key) % self.size

    def _find_slot(self, key):
        """
        Find the appropriate index for a given key using linear probing.
        Returns the index where the key is located or should be inserted.
        """

        index = self._hash(key)
        start_index = index
        first_deleted = None # Useful for case 2 only

        while True:
            entry = self.table[index]

            # Case 1: Empty slot (never used). Valid place for an entry
            if entry is None:
                return first_deleted if first_deleted is not None else index

            # case 2: Deleted slot. Valid place for an entry
            if entry is self.deleted:
                if first_deleted is None:
                    first_deleted = index

            else:
                # Case 3: key found
                if entry.key == key:
                    return index

            # OTHERWISE: collision. So, we move to the next index (linear probing).
            index = (index + 1) % self.size

            # If we returned to the starting index, the table is full.
            if index == start_index:
                if first_deleted is not None:
                    return first_deleted
                raise RuntimeError("HashTable is full")

    def _add_node_at_tail(self, node):
        """ Add a new node at the end of the doubly linked list."""
        if self.tail is None:
            self.head = node
            self.tail = node
            return

        self.tail.next = node
        node.prev = self.tail
        self.tail = node

    def _move_node_to_tail(self, node):
        """ Move an existing node to the end of the doubly linked list."""
        if node is self.tail:
            return  # Already the last element

        # Step 1: Detach node from its current position
        if node.prev:
            node.prev.next = node.next
        else:
            # Node was head
            self.head = node.next

        if node.next:
            node.next.prev = node.prev
        else:
            # Node was tail (should not happen here)
            pass

        node.prev = None
        node.next = None

        # step 2: Attach node at the tail
        self.tail.next = node
        node.prev = self.tail
        self.tail = node

    def insert(self, key, value):
        """Insert a new key-value pair or update an existing one."""
        index = self._find_slot(key)
        entry = self.table[index]

        # Case 1: key already exists, so update value
        if entry is not None and entry is not self.deleted and entry.key == key:
            entry.value = value
            # Move its node to the tail (most recent)
            if entry.node is not None:
                self._move_node_to_tail(entry.node)
            return

        # Case 2: new key -> create entry + node
        new_entry = Entry(key=key, value=value, node=None)
        new_node = Node(entry=new_entry)
        new_entry.node = new_node

        self.table[index] = new_entry

        # Add the node at the end of the linked list
        self._add_node_at_tail(new_node)

    def get(self, key):
        """Return the value associated with the key, or None if not found."""
        index = self._find_slot(key)
        entry = self.table[index]

        if entry is not None and entry is not self.deleted and entry.key == key:
            return entry.value

        return None

    def remove(self, key):
        """Remove a key-value pair from the table."""
        index = self._find_slot(key)
        entry = self.table[index]

        if entry is None or entry is self.deleted or entry.key != key:
            return  # Key does not exist, nothing to remove

        # Step 1: Remove node from the linked list
        node = entry.node

        # Detach node from the list
        if node.prev:
            node.prev.next = node.next
        else:
            # Node was head
            self.head = node.next

        if node.next:
            node.next.prev = node.prev
        else:
            # Node was tail
            self.tail = node.prev

        # Step 2: Mark the table entry as deleted
        self.table[index] = self.deleted

    def get_first(self):
        """Return the (key, value) of the least recently inserted/updated entry."""
        if self.head is None:
            return None
        entry = self.head.entry
        return (entry.key, entry.value)

    def get_last(self):
        """Return the (key, value) of the most recently inserted/updated entry."""
        if self.tail is None:
            return None
        entry = self.tail.entry
        return (entry.key, entry.value)