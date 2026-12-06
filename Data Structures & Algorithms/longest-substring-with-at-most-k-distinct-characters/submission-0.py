class Solution:
    def lengthOfLongestSubstringKDistinct(self, s: str, k: int) -> int:
        count = {}
        left = 0
        result = 0

        for right in range(len(s)):
            count[s[right]] = count.get(s[right], 0) + 1

            while len(count) > k:
                count[s[left]] -= 1

                if count[s[left]] == 0:
                    del count[s[left]]
                left += 1
            result = max(result, right-left+1)
        return result




