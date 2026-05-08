class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        out = [[strs[0]]]
        for i in range(1, len(strs)):
            added = False
            for j in range(len(out)):
                # print(f"{out[j]}   ---   {strs[i]}")
                if isAnagram(out[j][0], strs[i]):
                    # print("ANAGRAM FOUNDDED")
                    added = True
                    # print(f"BEFORE: {out}")
                    out[j].append(strs[i])
                    # print(f"AFTER: {out}")
                    break
            if not added:
                out.append([strs[i]])
        return out




def isAnagram(s1, s2):
    if sorted(s1) == sorted(s2):
        return True
    return False




