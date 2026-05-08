class Solution:

    def encode(self, strs: List[str]) -> str:
        out = ''
        for word in strs:
            wl = len(word)      # word length
            out += f"{wl}@{word}"
        # print(F"ENCRYPTED STRING: {out}")
        return out
        

    def decode(self, s: str) -> List[str]:
        out = []
        i = 0
        while i < len(s):
            word = ""
            wl = ""     # word length
            while s[i].isnumeric():
                wl += s[i]
                i += 1
            word = s[i+1:i+int(wl)+1]
            out.append(word)
            i += 1 + int(wl)
        return out







        # for word in strs:
        #     # add delimiter at start of word
        #     out += '@'
        #     for c in word:
        #         # case 1: first char of word, add delim
        #         if out[-1] == '@':
        #             out += f"{c}1"
        #         # case 2: matches previous char
        #         elif out[-2] == c:
        #             n = int(out[-1])
        #             out = out[:-1]
        #             out += str(n + 1)
        #         # case 3: new word char
        #         else:
        #             out += f"{c}1"