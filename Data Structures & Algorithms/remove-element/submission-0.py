class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        for elem in nums:
            nums.remove(elem)
        return len(nums)