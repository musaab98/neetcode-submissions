class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = dict()
        l = 0
        ans = 0
        for r in range(len(s)):
            if s[r] in count:
                count[s[r]] += 1
            else:
                count[s[r]] = 1
            while r - l + 1 - max(list(count.values())) > k:
                count[s[l]] -= 1
                l += 1
            ans = max(ans, r - l + 1)
        return ans