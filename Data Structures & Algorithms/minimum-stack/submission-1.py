class MinStack:

    def __init__(self):
        self.s = []     # regular stack
        self.m = []     # min stack, holds minimums

    def push(self, val: int) -> None:
        if not self.m:
            self.m.append(val)
        else:
            self.m.append(min(val, self.m[-1]))
        self.s.append(val)

    def pop(self) -> None:
        self.s.pop()
        self.m.pop()

    def top(self) -> int:
        return self.s[-1]

    def getMin(self) -> int:
        return self.m[-1]
