class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1
        arr = sorted(count, key=count.get, reverse=True)
        print(arr)
        return arr[:k]
