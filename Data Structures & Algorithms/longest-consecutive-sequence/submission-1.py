class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        m = dict()          # {val: [lo, hi] }
        # lo -> lowest consecutive value in chain
        # hi -> highest consecutive value in chain
        for val in nums:
            # skip duplicates
            if val in m:
                continue
            lo = val
            hi = val
            # check for val-1, get lo if found
            if val - 1 in m:
                lo = m[val - 1][0]
            # check for val+1, get hi if found
            if val + 1 in m:
                hi = m[val + 1][1]
            # add/update values for both ends of chain
            m[lo] = [lo, hi]
            m[hi] = [lo, hi]
            # update longest
            if hi - lo + 1 > longest:
                longest = hi - lo + 1
        return longest