class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = defaultdict(int)
        res = []

        for i in nums:
            seen[i] += 1

        ordered = sorted(seen, key=seen.get)

        for i in ordered[-k:]:
            res.append(i)

        return res