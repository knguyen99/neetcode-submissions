class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [0] * 9
        cols = [0] * 9
        boxes = [0] * 9

        for r in range(9):
            for c in range(9):
                if board[r][c] != ".":
                    mask = 1 << (int(board[r][c]) - 1)
                    boxnum = (r // 3) * 3 + (c // 3)
                    if rows[r] & mask != 0 or cols[c] & mask != 0 or boxes[boxnum] & mask != 0:
                        return False
                    rows[r] |= mask
                    cols[c] |= mask
                    boxes[boxnum] |= mask
        return True