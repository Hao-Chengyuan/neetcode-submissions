class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        seen = [0] * 26
        a = ord("a")

        for char_s, char_t in zip(s, t):
            seen[ord(char_s) - a] += 1
            seen[ord(char_t) - a] -= 1
        
        return not any(seen)