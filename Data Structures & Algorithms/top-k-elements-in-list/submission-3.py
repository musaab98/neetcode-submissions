class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        m = {}          # map -> {val: freq}
        for val in nums:
            if val in m:
                m[val] += 1
            else:
                m[val] = 1
        keys = list(zip(list(m.values()), list(m.keys())))
        print(keys.sort(reverse=True))
        out = []
        for i in range(k):
            out.append(keys[i][1])
        return out
