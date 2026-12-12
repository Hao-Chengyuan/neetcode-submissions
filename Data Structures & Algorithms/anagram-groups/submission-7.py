class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = defaultdict(list)

        for s in strs:
            s_sort = "".join(sorted(s))
            seen[s_sort].append(s)

        return list(seen.values())