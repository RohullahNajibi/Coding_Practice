class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        size = len(nums)
        for i in range(size):
            if i != nums[i]:
                return i
        return -1
        