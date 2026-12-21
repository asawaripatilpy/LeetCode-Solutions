class Solution(object):
    def possiblyEquals(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        n, m = len(s1), len(s2)

        seen = set()
        stack = [(0, 0, 0)]

        while stack:
            i, j, diff = stack.pop()

            if (i, j, diff) in seen:
                continue

            seen.add((i, j, diff))

            if i == n and j == m:
                if diff == 0:
                    return True
                continue

            # Read numbers from s1
            if i < n and s1[i].isdigit():
                num = 0
                while i < n and s1[i].isdigit():
                    num = num * 10 + int(s1[i])
                    i += 1
                    stack.append((i, j, diff + num))

            # Read numbers from s2
            elif j < m and s2[j].isdigit():
                num = 0
                while j < m and s2[j].isdigit():
                    num = num * 10 + int(s2[j])
                    j += 1
                    stack.append((i, j, diff - num))

            elif diff > 0:
                if j < m and s2[j].isalpha():
                    stack.append((i, j + 1, diff - 1))

            elif diff < 0:
                if i < n and s1[i].isalpha():
                    stack.append((i + 1, j, diff + 1))

            else:
                if i < n and j < m:
                    if s1[i] == s2[j]:
                        stack.append((i + 1, j + 1, 0))

        return False
