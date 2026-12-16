class TrieNode:
    def __init__(self, val: int = -1):
        self.val = val
        self.children = {}


class FileSystem:

    def __init__(self):
        self.root = TrieNode()

    def createPath(self, path: str, value: int) -> bool:
        components = path.split("/")
        cur = self.root
        for i in range(1, len(components) - 1):
            comp = components[i]
            if comp not in cur.children:
                return False
            cur = cur.children[comp]

        last = components[-1]
        if last in cur.children:
            return False
        cur.children[last] = TrieNode(value)
        return True

    def get(self, path: str) -> int:
        components = path.split("/")
        cur = self.root
        for i in range(1, len(components)):
            comp = components[i]
            if comp not in cur.children:
                return -1
            cur = cur.children[comp]
        return cur.val