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
            val = coord(matrix, m, n, mi)
            print(val)
            if val == target:
                return True
            elif val < target:
                lo = mi + 1
            elif val > target:
                hi = mi - 1
        return False






# gets matrix coordinates/value from binary search idx
def coord(matrix, m, n, idx):
    row = idx // n
    col = idx % n
    return matrix[row][col]






