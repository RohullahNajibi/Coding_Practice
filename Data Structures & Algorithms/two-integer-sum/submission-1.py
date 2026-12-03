class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict = {}
        for i, element in enumerate(nums):
            result = target - element
            if result in dict:
                return [dict[result], i]
            dict[element] = i
