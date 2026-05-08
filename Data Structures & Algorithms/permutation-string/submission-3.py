class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l = 0
        r = len(s1) - 1
        target = dict()
        letters = dict()            # {char: freq}
        # initialize target
        for c in s1:
            if c in target:
                target[c] += 1
            else:
                target[c] = 1
        # initialize letters
        for c in s2[l:r+1]:
            if c in letters:
                letters[c] += 1
            else:
                letters[c] = 1
        print("LETTERS:", letters)
        print("TARGET:", target)
        # iterate through s2
        while True:
            # check letters against target
            match = True
            for c in target:
                print("COMPARING:", letters, "with", target)
                if c not in letters or letters[c] != target[c]:
                    match = False
                    break
            if match:
                return True
            # update letters, right
            r += 1
            if r >= len(s2):
                break
            if s2[r] in letters:
                letters[s2[r]] += 1
            else:
                letters[s2[r]] = 1
            # update letters, left
            letters[s2[l]] -= 1
            l += 1
            print(l, r, s1, s2, s2[l], s2[r], letters)
        return False









