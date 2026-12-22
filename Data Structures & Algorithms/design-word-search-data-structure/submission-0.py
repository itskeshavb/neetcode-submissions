class TrieNode:
    def __init__(self):
        self.children = {}
        self.endofWord = False
class WordDictionary:
    def __init__(self):
        self.root = TrieNode()
        
    def addWord(self, word: str) -> None:
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.endofWord = True
        

    def search(self, word: str) -> bool:
        #run a dfs 
        n = len(word)
        cur = self.root

        def dfs(cur, idx):
            if idx == n:
                return cur.endofWord

            elif word[idx] in cur.children:
                return dfs(cur.children[word[idx]], idx + 1)

            elif word[idx] == ".":
                for child in cur.children.values():
                    if dfs(child, idx + 1):
                        return True

            return False

        return dfs(cur, 0)
    
        
