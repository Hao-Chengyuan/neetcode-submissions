class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        a = ord("a")

        for word in strs:
            count = [0] * 26
            for s in word:
                count[ord(s) - a] += 1
            groups[tuple(count)].append(word)
        
        return list(groups.values())