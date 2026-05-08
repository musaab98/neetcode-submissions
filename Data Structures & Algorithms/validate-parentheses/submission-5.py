class Solution:
    def isValid(self, s: str) -> bool:
        ls = ['(', '[', '{']
        rs = [')', ']', '}']
        stack = []
        for c in s:
            # checks parenthesis > brackets > curly
            for i in range(3):
                # pushes to stack if opener
                if c == ls[i]:
                    stack.append(c)
                    break
                # checks if c is closer
                if c == rs[i]:
                    # if no openers in stack, return false
                    if len(stack) == 0:
                        return False
                    # pops stack if matching opener is found
                    if stack[-1] == ls[i]:
                        stack.pop()
                        break
                    # if wrong opener is in stack, return false
                    return False
        # return true if stack is empty
        if len(stack) == 0:
            return True
        # stack has unclosed openers, therefore return false
        return False








