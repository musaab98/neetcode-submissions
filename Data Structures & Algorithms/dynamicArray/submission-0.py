class DynamicArray:
    
    def __init__(self, capacity: int):
        self.arr = [None] * capacity   # initialize with capacity
        self.length = 0         # num of elements in arr
        print('initialized: ' + str(self.arr))

    def get(self, i: int) -> int:
        return self.arr[i]      # get element at index i

    def set(self, i: int, n: int) -> None:
        self.arr[i] = n         # set element at index i

    def pushback(self, n: int) -> None:
        # calls resize if at capacity
        print("before: " + str(self.arr))
        if self.length == len(self.arr):
            self.resize()
        # inserts at last element, then updates length
        self.arr.insert(self.length, n)
        self.arr.pop()
        self.length += 1
        print("after: " + str(self.arr))

    def popback(self) -> int:
        # updates length then pops last element
        self.length -= 1
        n = self.arr[self.length]
        self.arr[self.length] = None
        return n

    def resize(self) -> None:
        # doubles capacity
        self.arr.extend([None] * len(self.arr))

    def getSize(self) -> int:
        return self.length
    
    def getCapacity(self) -> int:
        return len(self.arr)
