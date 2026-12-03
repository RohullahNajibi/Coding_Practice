class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        total = 1
        for i in range(len(nums)-1):
            if (nums[i] != nums[i+1]):
                #nums[total] = nums[i+1]
                total += 1
        return total