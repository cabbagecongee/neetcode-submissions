class TrieNode:
    def __init__(self):
        self.children = {}
        self.end_word = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        
    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if curr.children.get(c) is None:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.end_word = True
    
    def _search_helper(self, word, curr):
        for i, c in enumerate(word):
            if c == '.':
                for child in curr.children.items():
                    if self._search_helper(word[i+1:], child[1]):
                        return True
                return False
            if curr.children.get(c) is None:
                return False
            curr = curr.children[c]
        return curr.end_word
            
    def search(self, word: str) -> bool:
        curr = self.root

        for i, c in enumerate(word):
            if c == '.':
                for child in curr.children.items():
                    if self._search_helper(word[i+1:], child[1]):
                        return True
                return False
            if curr.children.get(c) is None:
                return False
            curr = curr.children[c]
        return curr.end_word


    
