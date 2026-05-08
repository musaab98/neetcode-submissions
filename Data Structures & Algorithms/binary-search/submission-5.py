class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo = 0
        avg = 0
        hi = len(nums)-1
        if len(nums) == 1:
            if nums[0] == target:
                return 0
            return -1
        while lo < hi:
            if nums[lo] == target:
                return lo
            if nums[hi] == target:
                return hi
            avg = (hi + lo) // 2 
            print(f"{lo} - {avg} - {hi}")
            if nums[avg] < target:
                lo = avg
            elif nums[avg] > target:
                hi = avg
            else:
                return avg
            if hi - lo == 1:
                return -1
        return -1