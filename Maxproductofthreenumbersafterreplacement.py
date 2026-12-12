class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort(key=abs)

        n = len(nums)

        return abs(nums[-1]) * abs(nums[-2]) * 100000

        
