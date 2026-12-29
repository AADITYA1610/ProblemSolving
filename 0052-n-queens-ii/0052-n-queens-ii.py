
class Solution:
    def totalNQueens(self, n: int) -> int:

        count = 0

        cols = set()
        diagonals = set()
        anti_diagonals = set()

        def backtrack(row):
            nonlocal count

            # All queens successfully placed
            if row == n:
                count += 1
                return

            for col in range(n):

                # Check if position is safe
                if col in cols or (row - col) in diagonals or (row + col) in anti_diagonals:
                    continue

                # Place queen
                cols.add(col)
                diagonals.add(row - col)
                anti_diagonals.add(row + col)

                # Move to next row
                backtrack(row + 1)

                # Backtrack
                cols.remove(col)
                diagonals.remove(row - col)
                anti_diagonals.remove(row + col)

        backtrack(0)

        return count
