class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows,cols = len(board), len(board[0])
        

        for r in range(rows):
            seen = set()
            for c in range(cols):
                val = board[r][c]
                if board[r][c] not in seen:
                    seen.add(val)
                elif board[r][c] == '.':
                    continue
                else:
                    return False

        for c in range(cols):
            seen = set()
            for r in range(rows):
                val = board[r][c]
                if board[r][c] not in seen:
                    seen.add(val)
                elif board[r][c] == '.':
                    continue
                else:
                    return False
        
        boxes = {}
        for r in range(rows):
            for c in range(cols):
                val = board[r][c]
                if val == '.':
                    continue
                key = (r // 3, c // 3)
                if key not in boxes:
                    boxes[key] = set()
                if val in boxes[key]:
                    return False
                boxes[key].add(val)
        return True

        
