class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # BAD SOLUTION -> O(n^2)
        # out = []
        # for i in range(len(nums)):
        #     for j in range(i+1, len(nums)):
        #         if nums[i] + nums[j] == target:
        #             out = sorted([i, j])
        #             return out
        # return out

        # Good Solution
        m = {}
        for i in range(len(nums)):
            dif = target - nums[i]
            if dif in m:
                return sorted([m[dif], i])
            m[nums[i]] = i
        return []








