class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        l = 1
        for index in range(1, len(nums)):
            if nums[index] != nums[index - 1]:
                nums[l] = nums[index]
                l += 1
        return l 