class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows,cols = len(board),len(board[0])


        # row
        for r in range(rows):
            seen = set()
            for c in range(cols):
                val = board[r][c]
                if board[r][c] == '.':
                    continue
                elif board[r][c] not in seen:
                    seen.add(val)
                else:
                    return False
         # col
        for c in range(cols):
            seen = set()
            for r in range(rows):
                val = board[r][c]
                if board[r][c] == '.':
                    continue
                elif board[r][c] not in seen:
                    seen.add(val)
                else:
                    return False

        # square
        boxes = {}
        for r in range(rows):
            for c in range(cols):
                key = (r // 3 , c // 3)
                val = board[r][c]
                if key not in boxes:
                    boxes[key] = set()
                if board[r][c] == '.':
                    continue
                elif board[r][c] not in boxes[key]:
                    boxes[key].add(val)
                else:
                    return False

        return True



        