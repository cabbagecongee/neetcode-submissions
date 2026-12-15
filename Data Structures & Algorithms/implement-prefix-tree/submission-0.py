class TrieNode:
    def __init__(self):
        self.children = {}
        self.end_word = False
class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root

        for c in word:
            if curr.children.get(c) is None:
                curr.children[c] = TrieNode()
            curr = curr.children[c]    
        curr.end_word = True

    def search(self, word: str) -> bool:
        curr = self.root

        for c in word:
            if curr.children.get(c) is None:
                return False
            curr = curr.children[c]
        return curr.end_word

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for c in prefix:
            if curr.children.get(c) is None:
                return False
            curr = curr.children[c]
        return True

        
        