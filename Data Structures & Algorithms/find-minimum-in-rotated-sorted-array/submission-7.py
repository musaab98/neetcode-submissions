class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1
        for x in range(len(nums)):
            # section has 1 item or is already sorted
            if nums[l] <= nums[r]:
                return nums[l]
            # found min, return it
            mid = (l + r) // 2
            if nums[mid] < nums[mid-1]:
                return nums[mid]
            # mid is bigger, go right
            if nums[mid] >= nums[l]:
                l = mid + 1            
            # mid is smaller, go left
            elif nums[mid] < nums[l]:
                r = mid - 1
            else:
                raise Exception(f"fish sticks: {nums[mid]}")
        raise Exception(f"chicken nuggets: {nums[mid]}")




    """
    answer in psuedocode:
    l = nums[0]
    idx = len(nums) // 2
    if idx > nums
        go right
    if idx is smaller than nums:
        if idx is pivot
            return pivot
        else go left
    """








