class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # trivial brute force approach -> O(n^2)
        out = [0] * len(temperatures)
        for i in range(len(temperatures)):
            count = 1
            for j in range(i+1, len(temperatures)):
                if temperatures[j] > temperatures[i]:
                    out[i] = count
                    break
                else:
                    count += 1
        return out