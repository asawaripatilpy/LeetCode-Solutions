class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        ans = ""

        for word in words:
            ans += word

            if ans == s:
                return True

            if len(ans) > len(s):
                return False

        return False

        
