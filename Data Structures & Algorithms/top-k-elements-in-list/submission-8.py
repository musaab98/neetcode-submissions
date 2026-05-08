class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = dict()
        for n in nums:
            if n in d:
                d[n] += 1
            else:
                d[n] = 1
        items = d.items()
        pairs = []
        for n in items:
            pairs.append((n[1], n[0]))
        pairs.sort(reverse=True)
        ans = []
        for i in range(k):
            ans.append(pairs[i][1])
        return ans






