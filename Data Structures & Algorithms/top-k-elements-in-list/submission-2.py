class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        m = {}          # {num: freq}
        for i in nums:
            if i in m:
                m[i] += 1
            else:
                m[i] = 1
        out = []
        for i in range(k):
            l = list(m.values())
            idx = l.index(max(l))
            target = list(m.keys())[idx]
            out.append(target)
            m.pop(target)
        # out = sorted(list(m.keys()), reverse=True)
        # print(m)
        # print(out)
        return sorted(out[0:k])









