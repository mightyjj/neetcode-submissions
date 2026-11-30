class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = collections.defaultdict(list)

        for word in strs:
            count = [0] * 26
            for char in word:
                pos = ord(char) - ord('a')
                count[pos] += 1
            key = tuple(count)
            res[key].append(word)
        
        return list(res.values())