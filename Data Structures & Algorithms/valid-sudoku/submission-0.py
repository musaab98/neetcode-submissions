class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check rows
        for row in board:
            numbers = set()
            for n in row:
                if n != '.' and n in numbers:
                    return False
                numbers.add(n)
            print(f"row: {numbers}")
        # check cols (board[row][col])
        for i in range(9):          # column i
            numbers = set()
            for j in range(9):      # row j
                n = board[j][i]
                if n != '.' and n in numbers:
                    return False
                numbers.add(n)
            print(f"column: {numbers}")
        # check cells
        for row in range(0, 9, 3):
            for col in range(0, 9, 3):
                print(f"ROW: {row} ---- COL: {col}")
                if not checkCell(board, row, col):
                    return False
        return True


def checkCell(board, row, col):
    numbers = set()
    for i in range(3):
        for j in range(3):
            n = board[row+i][col+j]
            if n != '.' and n in numbers:
                return False
            numbers.add(n)
    return True









