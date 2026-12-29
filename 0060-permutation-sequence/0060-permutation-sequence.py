
class Solution:
    def getPermutation(self, n: int, k: int) -> str:

        nums = [str(i) for i in range(1, n + 1)]

        # Convert k to zero-based indexing
        k -= 1

        # Calculate factorial
        fact = 1
        for i in range(1, n):
            fact *= i

        result = []

        while nums:

            # Find the index of the required number
            index = k // fact

            result.append(nums.pop(index))

            # Update k
            k %= fact

            # Update factorial
            if nums:
                fact //= len(nums)

        return "".join(result)
