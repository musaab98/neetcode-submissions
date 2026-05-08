class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        m = dict()              # {num: count}
        for n in nums:
            if n in m:
                m[n] += 1
            else:
                m[n] = 1
        out = []
        for i in range(k):
            maxpair = []
            for n, count in m.items():
                if not maxpair or count > maxpair[1]:
                    maxpair = [n, count]
            out.append(maxpair[0])
            m.pop(maxpair[0])
        return out
        