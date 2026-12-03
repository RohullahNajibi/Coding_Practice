class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        list = []
        counter = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                counter += 1
            else:
                counter = 0
            list.append(counter)
        return max(list)
        