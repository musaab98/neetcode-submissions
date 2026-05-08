class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        out = set()
        arr = sorted(nums)
        for i in range(len(arr)):
            a = arr[i]
            lo = i + 1
            hi = len(arr) - 1
            while lo < hi:
                # do two sum with remaining array normally
                b = arr[lo]
                c = arr[hi]
                if a + b + c == 0:
                    out.add((a, b, c))
                    print(f"added {a}, {b}, {c}")
                    hi -= 1
                elif a + b + c > 0:
                    hi -= 1
                elif a + b + c < 0:
                    lo += 1
        return list(out)












