class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict = {}
        for i, num in enumerate(nums):
            result = target - num
            if result in dict:
                return [dict[result], i]
            dict[num] = i
