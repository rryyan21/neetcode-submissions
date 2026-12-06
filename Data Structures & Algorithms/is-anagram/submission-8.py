class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen = {}

        for i in s:
            if i not in seen:
                seen[i] = 1
            else:
                seen[i] += 1

        for i in t:
            if i not in seen:
                return False
            else:
                seen[i] -= 1

        for key, val in seen.items():
            if val != 0:
                return False

        return True