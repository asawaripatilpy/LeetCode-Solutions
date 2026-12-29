class Solution(object):
    def maxProfit(self, n, edges, score):
        """
        :type n: int
        :type edges: List[List[int]]
        :type score: List[int]
        :rtype: int
        """
        pre = [0] * n

        for u, v in edges:
            pre[v] |= (1 << u)

        # dp[mask] = maximum profit after processing
        # all nodes present in mask
        size = 1 << n
        dp = [-1] * size

        dp[0] = 0

        for mask in range(size):
            if dp[mask] == -1:
                continue

            # Next position (1-based)
            pos = bin(mask).count('1') + 1

            for i in range(n):
                # Skip already processed nodes
                if mask & (1 << i):
                    continue

                # Check whether all prerequisites are processed
                if (pre[i] & mask) == pre[i]:

                    new_mask = mask | (1 << i)

                    profit = dp[mask] + score[i] * pos

                    dp[new_mask] = max(
                        dp[new_mask],
                        profit
                    )

        return dp[size - 1]

        
