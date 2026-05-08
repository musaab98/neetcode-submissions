class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # O(n) solution
        lo = 0
        hi = len(numbers) - 1
        while lo != hi:
            # keeps reducing hi until it's less than target
            # if numbers[hi] > target:
            #     hi -= 1
            #     continue
            print(f"{hi} - {lo}")
            # case 1: pair found, return pair
            if numbers[lo] + numbers[hi] == target:
                return [lo + 1, hi + 1]
            # case 2: lo + hi < target, increase lo
            elif numbers[lo] + numbers[hi] < target:
                lo += 1
            # case 3: lo + hi > target, decrease hi   
            else:
                hi -= 1
       

        # this should never happen
        return []

        
        # brute force
        # for i in range(len(numbers)):
        #     for j in range(i + 1, len(numbers)):
        #         if numbers[i] + numbers[j] == target:
        #             return [i + 1, j + 1]