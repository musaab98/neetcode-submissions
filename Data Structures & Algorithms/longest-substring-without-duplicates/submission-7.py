class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        m = {}      # {char: index}
        Max = 0
        length = 0
        lo = 0
        for i, c in enumerate(s):
            if c not in m:
                m[c] = i
                length += 1
                Max = max(length, Max)
            else:
                old = m[c]
                while lo <= old:
                    del m[s[lo]]
                    length -= 1
                    lo += 1
                m[c] = i
                length += 1
        return Max












