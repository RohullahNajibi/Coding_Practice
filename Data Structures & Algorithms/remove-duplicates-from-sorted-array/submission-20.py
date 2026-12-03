class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        l = 1
        for index in range(1, length):
            if arr[index] != arr[index - 1]:
                arr[l] = arr[index]
                l += 1
        return l 