class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # convert index to (row, val) coordinate
        # row = idx / n
        # col = idx % n
        m = len(matrix)         # rows
        n = len(matrix[0])      # cols
        # normal binary search
        lo = 0
        hi = m * n - 1
        while lo <= hi:
            mi = (hi + lo) // 2
            # convert index to coordinate
            row = mi // n
            col = mi % n
            val = matrix[row][col]
            # check coordinate, then return or update index
            if val == target:
                return True
            elif val < target:
                lo = mi + 1
            elif val > target:
                hi = mi - 1
        return False






