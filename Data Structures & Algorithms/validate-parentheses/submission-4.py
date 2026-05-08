class Solution:
    def isValid(self, s: str) -> bool:
        ls = ['(', '[', '{']
        rs = [')', ']', '}']
        stack = []
        for c in s:
            print(f"current stack: {stack}")
            for i in range(3):
                if c == ls[i]:
                    stack.append(c)
                    print(f"added {c}")
                    break
                if c == rs[i]:
                    if len(stack) == 0:
                        return False
                    if stack[-1] == ls[i]:
                        print(f"removed {stack[-1]}")
                        stack.pop()
                        break
                    print(f"{c} does enclose {stack[-1]}")
                    return False
        print(f"final stack: {stack}")
        if len(stack) == 0:
            return True
        return False








