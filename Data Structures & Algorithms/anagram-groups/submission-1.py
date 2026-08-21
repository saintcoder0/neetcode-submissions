class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for r in strs:
            count = [0] * 26
            for s in r:
                count[ord(s) - ord('a')] += 1
            res[tuple(count)].append(r)
        
        return list(res.values())