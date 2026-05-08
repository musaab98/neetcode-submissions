class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = dict()
        for i in range(len(nums)):
            compliment = target - nums[i]
            if compliment in d:
                ans = [i, d[compliment]]
                return sorted(ans)
            d[nums[i]] = i