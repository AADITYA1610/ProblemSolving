
from collections import deque
from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        # Build prefix sums
        P = [0] * (n + 1)
        C = [0] * (n + 1)

        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        INF = float('inf')

        # dp_prev[t]: minimum cost for first t elements
        # using exactly (groups - 1) subarrays
        dp_prev = [INF] * (n + 1)
        dp_prev[0] = 0

        ans = INF

        for groups in range(1, n + 1):
            dp_cur = [INF] * (n + 1)
            hull = deque()

            for r in range(groups, n + 1):

                # Add the possible previous partition point
                t = r - 1

                if dp_prev[t] != INF:
                    m = -C[t]
                    b = dp_prev[t]

                    # Remove unnecessary lines from the back
                    while len(hull) >= 2:
                        m1, b1 = hull[-2]
                        m2, b2 = hull[-1]

                        if ((b2 - b1) * (m2 - m) >=
                                (b - b2) * (m1 - m2)):
                            hull.pop()
                        else:
                            break

                    hull.append((m, b))

                # x = prefix sum of nums + k * current group
                x = P[r] + k * groups

                # Remove lines that are no longer optimal
                while len(hull) >= 2:
                    m1, b1 = hull[0]
                    m2, b2 = hull[1]

                    if m2 * x + b2 <= m1 * x + b1:
                        hull.popleft()
                    else:
                        break

                # Calculate minimum cost
                m, b = hull[0]
                dp_cur[r] = x * C[r] + m * x + b

            ans = min(ans, dp_cur[n])
            dp_prev = dp_cur

        return ans
