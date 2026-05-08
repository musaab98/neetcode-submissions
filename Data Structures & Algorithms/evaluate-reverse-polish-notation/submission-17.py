class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        if len(tokens) == 1:
            return int(tokens[0])
        stack = []
        for c in tokens:
            if c.isnumeric() or c[0] == '-' and len(c) > 1:
                stack.append(int(c))
                continue
            print(stack)
            b = stack.pop()
            a = stack.pop()
            if c == '+':
                stack.append(a + b)
            if c == '-':
                stack.append(a - b)
            if c == '*':
                stack.append(a * b)
            if c == '/':
                val = a // b
                if a / b < 0 and a % b != 0:
                    val += 1
                stack.append(val)
        return stack[-1]