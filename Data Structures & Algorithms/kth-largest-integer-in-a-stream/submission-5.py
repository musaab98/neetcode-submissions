class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.q = sorted(nums, reverse=True) + [-1001]
        self.q = self.q[0:k]
        self.k = k
        # max = nums[0]
        # for i in range(len(nums)):
        #     if nums[i] >= max:
        #         self.q.insert(0, nums[i])
        #     else:
        #         self.q.append(nums[i])
        print("MAX PRIORITY QUEUE:", self.q)


    def add(self, val: int) -> int:
        if val <= self.q[self.k-1]:
            return self.q[self.k-1]
        for i in range(self.k):
            if val >= self.q[i]:
                self.q.insert(i, val)
                return self.q[self.k-1]
        return -1
        
        
