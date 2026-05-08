class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # Optimal Solution -> O(n)
        stack = [(temperatures[0], 0)]
        out = [0] * len(temperatures)
        for i, n in enumerate(temperatures[1:]):
            if n <= stack[-1][0]:
                stack.append((n, i+1))
            else:       # pop from stack
                while stack and n > stack[-1][0]:
                    out[stack[-1][1]] = i+1 - stack[-1][1]
                    stack.pop()
                # push to stack
                stack.append((n, i+1))
            print(f"stack: {stack}")
            print(f"out: {out}")
        return out








        # trivial brute force approach -> O(n^2)
        # out = [0] * len(temperatures)
        # for i in range(len(temperatures)):
        #     count = 1
        #     for j in range(i+1, len(temperatures)):
        #         if temperatures[j] > temperatures[i]:
        #             out[i] = count
        #             break
        #         else:
        #             count += 1
        # return out