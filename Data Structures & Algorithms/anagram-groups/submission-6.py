class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = collections.defaultdict(list)

        for word in strs:
            key = "".join(sorted(word))
            res[key].append(word)
        
        return list(res.values())