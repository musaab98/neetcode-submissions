class LinkedList:
    
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0
    
    def get(self, index: int) -> int:
        if index < 0 or index >= self.length:
            return -1
        curr = self.head
        for i in range(index):
            curr = curr.next
        return curr.value
        

    def insertHead(self, val: int) -> None:
        node = Node(val)
        # if empty: set head/tail
        if self.length == 0:
            self.head = node
            self.tail = node
        # point node to old head > update new head to node
        else:
            node.next = self.head
            self.head = node
        self.length += 1

    def insertTail(self, val: int) -> None:
        node = Node(val)
        # if empty: set head/tail
        if self.length == 0:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.length += 1

    def remove(self, index: int) -> bool:
        if self.length == 0 or index >= self.length:
            return False
        elif self.length == 1:
            self.head = None
            self.tail = None
            self.length -= 1
            return True
        # removes head
        elif index == 0:
            self.head = self.head.next
            self.length -= 1
            return True
        # removes tail node
        elif index == self.length - 1:
            curr = self.head
            for i in range(index-1):
                curr = curr.next
            curr.next = None
            self.tail = curr
            self.length -= 1
            return True
        # removes middle node
        curr = self.head
        for i in range(index-1):
            curr = curr.next
        curr.next = curr.next.next
        self.length -= 1
        return True
        

    def getValues(self) -> List[int]:
        if self.length == 0:
            return []
        elif self.length == 1:
            return [self.head]
        values = []
        curr = self.head
        while curr != None:
            values.append(curr.value)
            curr = curr.next
        return values

        

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None



