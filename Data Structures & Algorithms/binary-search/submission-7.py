class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo = 0
        hi = len(nums) - 1
        if len(nums) == 1 and target == nums[0]:
            return 0
        while lo <= hi:
            # if nums[lo] == target:
            #     return lo
            # if nums[hi] == target:
            #     return hi
            mid = (hi + lo) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                lo = mid + 1
            else:
                hi = mid - 1
        return -1