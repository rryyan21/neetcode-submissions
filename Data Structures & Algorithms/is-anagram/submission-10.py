class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_map = defaultdict(int)
        if len(s) != len(t):
            return False

        for i in s:
            s_map[i] += 1

        for i in t:
            s_map[i] -= 1

        for i in s_map.values():
            if i > 0: 
                return False

        return True