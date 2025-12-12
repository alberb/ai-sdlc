class DataStore:
    """In-memory store for to-do items."""
    def __init__(self):
        self._items = {}
        self._next = 1

    def get_all(self):
        # No change needed
        return list(self._items.values())

    def create(self, name):
        if not name:
            raise ValueError("Name required")
        item = { "id": self._next, "name": name }
        self._items[self._next] = item
        self._next += 1
        return item

    def update(self, item_id, new_name):
        try:
            item = self._items[item_id]
        except KeyError:
            raise KeyError(f"Item {item_id} not found")
        if new_name:
            item["name"] = new_name
        return item

    def delete(self, item_id: int) -> None:
        """Remove an item or raise KeyError."""
        try:
            del self._items[item_id]
        except KeyError:
            raise KeyError(f"Item {item_id} not found")

    def search(self, q: str):
        """Search items by a substring of their name (case-insensitive).

        If q is falsy/empty, return all items. Otherwise return a list
        of items whose name includes the lowercase form of q.
        """
        if not q:
            return list(self._items.values())
        q_lower = q.lower()
        # Use generator expression for efficiency, then convert to list
        return [item for item in self._items.values() if q_lower in item["name"].lower()]
