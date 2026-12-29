
class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:

        result = []
        board = [["."] * n for _ in range(n)]

        cols = set()
        diagonals = set()
        anti_diagonals = set()

        def backtrack(row):

            # All queens successfully placed
            if row == n:
                result.append(["".join(r) for r in board])
                return

            for col in range(n):

                # Check if position is under attack
                if col in cols or (row - col) in diagonals or (row + col) in anti_diagonals:
                    continue

                # Place queen
                board[row][col] = "Q"
                cols.add(col)
                diagonals.add(row - col)
                anti_diagonals.add(row + col)

                # Move to next row
                backtrack(row + 1)

                # Backtrack: remove queen
                board[row][col] = "."
                cols.remove(col)
                diagonals.remove(row - col)
                anti_diagonals.remove(row + col)

        backtrack(0)

        return result
