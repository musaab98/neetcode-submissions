class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # 1: start at leftmost block
        # 2: keep going right while blocks increase in size
        # 3: hit a wall where height decreases
            # pop from stack and update each 
        ans = 0
        stack = []      # (index, height)
        for i, h in enumerate(heights):
            smallest = i
            while stack and stack[-1][1] > h:
                old_index, old_height = stack.pop()
                area = old_height * (i - old_index)
                print(f"({i} - {old_index}) * {old_height} = {area}")
                ans = max(ans, area)
                smallest = old_index
            print(f"added {smallest}: {h}")
            stack.append((smallest, h))
        
        while stack:
            ans = max(ans, (len(heights) - stack[-1][0]) * stack[-1][1])
            stack.pop()
        return ans





# class Stack:
#     def __init__(self, top=None)
#         self.top = top
#         self.prev = None
    
#     def push(self, val):
#         self.top = Node(val, prev)

#     def peak(self):
#         return self.top.val
    
#     def pop(self):
#         n = self.top.val
#         self.top = self.top.prev
#         return n

# class Node:
#     def __init__(self, val=None, prev=None):
#         self.val = val
#         self.prev = prev


