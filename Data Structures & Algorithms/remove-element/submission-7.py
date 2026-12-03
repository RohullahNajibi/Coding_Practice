class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        i = 0
        size = len(nums)
        while i < size-1:
            if nums[i] == nums[i + 1]:
                nums.pop(i)
                size -= 1
                i -= 1
            i += 1
        return len(nums)
