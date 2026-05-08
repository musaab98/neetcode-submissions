class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        m = {}      # content: {"chars": [words]}
        for s in strs:
            arr = [0] * 26
            for c in s:
                idx = ord(c) - ord('a')
                arr[idx] += 1
            if tuple(arr) in m:
                m[tuple(arr)].append(s)
            else:
                m[tuple(arr)] = [s]
        return list(m.values())




