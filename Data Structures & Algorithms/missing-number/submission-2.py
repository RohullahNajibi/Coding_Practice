class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        size = len(nums)
        #seen = set()
        for i in range(size):
            if i not in nums:
                return i
        return i + 1
        