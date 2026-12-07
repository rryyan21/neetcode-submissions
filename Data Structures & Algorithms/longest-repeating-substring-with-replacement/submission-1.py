from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = 0
        seen = defaultdict(int)
        left = 0
        longest = 0

        for right in range(len(s)):
            seen[s[right]] += 1
            while (right - left + 1) - max(seen.values()) > k:
                seen[s[left]] -= 1
                left += 1
            longest = max(longest, right - left + 1)
        
        return longest

            