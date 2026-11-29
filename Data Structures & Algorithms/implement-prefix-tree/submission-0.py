class PrefixTree:

    def __init__(self):
        self.trie = {} # will set "/" = "/" as end of word

    def insert(self, word: str) -> None:
        curr = self.trie
        
        for i in range(len(word)):
            if word[i] not in curr:
                curr[word[i]] = {}
            curr = curr[word[i]]
        
        curr["/"] = "/"

    def search(self, word: str) -> bool:
        curr = self.trie

        for i in range(len(word)):
            if word[i] not in curr:
                return False
            curr = curr[word[i]]
        
        return True if "/" in curr else False
        
    def startsWith(self, prefix: str) -> bool:
        curr = self.trie

        for i in range(len(prefix)):
            if prefix[i] not in curr:
                return False
            curr = curr[prefix[i]]
        
        return True
            
        