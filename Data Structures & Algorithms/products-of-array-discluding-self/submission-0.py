class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        out = [1] * len(nums)
        for i in range(len(nums)):
            for j in range(len(nums)):
                # exclude self
                if i == j:
                    continue
                # multiply out[i] from nums[j]
                out[i] *= nums[j]
        return out
