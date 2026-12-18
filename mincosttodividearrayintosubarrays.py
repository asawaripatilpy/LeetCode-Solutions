class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        
        n = len(nums)

        P = [0] * (n + 1)
        Q = [0] * (n + 1)

        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            Q[i + 1] = Q[i] + cost[i]

        INF = 10**30
        prev = [INF] * (n + 1)
        prev[0] = 0

        ans = INF

        for t in range(1, n + 1):
            hull = deque()
            cur = [INF] * (n + 1)

            for r in range(t - 1, n):

                m = -Q[r]
                b = prev[r]

                while len(hull) >= 2:
                    m1, b1 = hull[-2]
                    m2, b2 = hull[-1]

                    if (b2 - b1) * (m2 - m) >= \
                       (b - b2) * (m1 - m2):
                        hull.pop()
                    else:
                        break

                hull.append((m, b))

                x = P[r + 1] + k * t

                while len(hull) >= 2:
                    m1, b1 = hull[0]
                    m2, b2 = hull[1]

                    if m1 * x + b1 >= m2 * x + b2:
                        hull.popleft()
                    else:
                        break

                cur[r + 1] = (
                    x * Q[r + 1] +
                    hull[0][0] * x +
                    hull[0][1]
                )

            ans = min(ans, cur[n])
            prev = cur

        return ans
