class Solution:
    def appealSum(self, s: str) -> int:

        n = len(s)
        last = [-1] * 26

        total = 0

        for i, char in enumerate(s):
            index = ord(char) - ord('a')

            contribution = (i - last[index]) * (n - i)

            total += contribution

            last[index] = i

        return total