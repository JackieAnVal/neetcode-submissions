class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        ans = 0
        l = 0
        for r in range(len(s)):
            letter = s[r]
            if letter in seen and seen[letter] >= l:
                l = seen[letter] + 1
            seen[letter] = r
            ans = max(ans, r - l + 1)
        return ans

        #abcabcbb
        #l = 0
        #r = 1
        #letter = b
        #seen = {a: 0, b: 1}
        #ans = 1