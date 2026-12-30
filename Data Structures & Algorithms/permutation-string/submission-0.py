class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        chars = {}
        left = 0

        for i in s1:
            if i not in chars:
                chars[i] = 1
            else:
                chars[i] += 1

        for right, c in enumerate(s2):
            if c in chars:
                chars[c] -= 1

            if right - left + 1 > len(s1):
                out = s2[left]
                if out in chars:
                    chars[out] += 1
                left += 1

            if right - left + 1 == len(s1) and all(count == 0 for count in chars.values()):
                return True

        return False