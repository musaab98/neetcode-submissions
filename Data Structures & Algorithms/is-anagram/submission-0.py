class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        if len(s) == 0:
            return True
        smap = {}
        tmap = {}
        for i, j in zip(s, t):
            # print(i + ": " + j)
            try:
                smap[i] += 1
            except:
                smap[i] = 1
            try:
                tmap[j] += 1
            except:
                tmap[j] = 1
        # print(smap)
        # print(tmap)
        for i in smap:
            try:
                if smap[i] != tmap[i]:
                    return False
            except:
                return False
        return True




