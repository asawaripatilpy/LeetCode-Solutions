class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        diff = [0] * (n + 1)

        # Mark existing bulb coverage
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        ans = 0
        active = 0
        i = 0

        while i < n:
            active += diff[i]

            if active > 0:
                i += 1
                continue

            # Place a new bulb at i + 1 if possible
            pos = min(i + 1, n - 1)
            ans += 1

            # Its illumination covers pos-1 to pos+1
            left = max(0, pos - 1)
            right = min(n - 1, pos + 1)

            diff[left] += 1
            diff[right + 1] -= 1

            active += 1
            i += 1

        return ans
