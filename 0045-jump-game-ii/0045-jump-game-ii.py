
class Solution:
    def jump(self, nums: List[int]) -> int:

        jumps = 0
        current_end = 0
        farthest = 0

        for i in range(len(nums) - 1):

            # Find the farthest reachable index
            farthest = max(farthest, i + nums[i])

            # Current jump range is completed
            if i == current_end:
                jumps += 1
                current_end = farthest

        return jumps
