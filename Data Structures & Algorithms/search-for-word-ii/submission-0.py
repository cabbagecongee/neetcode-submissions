class TrieNode:
    def __init__(self):
        self.children = {}
        self.end_word = False
        self.word = None

class Trie:
    def __init__(self):
        self.root = TrieNode()
    def addWord(self, word):
        curr = self.root
        for c in word:
            if curr.children.get(c) is None:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.end_word = True
        curr.word = word
    
class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        trie = Trie()
        visited = set()
        output = []
        for word in words:
            trie.addWord(word)

        def recurse(i, j, curr):
            c = board[i][j]
            if curr.children.get(c) is None:
                return 
            nxt = curr.children[c]
            visited.add((i, j))

            if nxt.end_word:
                output.append(nxt.word)
                nxt.end_word = False

            for dir in directions:
                x = i + dir[0]
                y = j + dir[1]

                if 0 <= x < len(board) and 0 <= y < len(board[0]) and (x, y) not in visited:
                    recurse(x, y, nxt)
            visited.remove((i, j))
        
        for row in range(len(board)): 
            for col in range(len(board[0])):
                recurse(row, col, trie.root)
        return output


