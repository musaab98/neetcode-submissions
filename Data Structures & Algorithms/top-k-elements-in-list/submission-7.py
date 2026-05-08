class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        m = dict()              # {num: count}
        for n in nums:
            if n in m:
                m[n] += 1
            else:
                m[n] = 1
        out = []
        pairs = [None] * (len(nums) + 1)
        print(pairs)
        print(m.items())
        for n, count in m.items():
            if pairs[count]:
                pairs[count].append(n)
            else:
                pairs[count] = [n]
        print(pairs)
        for i in pairs[::-1]:
            if i:
                for val in i:
                    out.append(val)
                    k -= 1
                    if k == 0:
                        return out
        return out










