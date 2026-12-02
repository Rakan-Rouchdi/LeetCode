class Node:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.memory = {}
        self.left = Node(0, 0)
        self.right = Node(0, 0)
        self.left.next, self.right.prev = self.right, self.left
        # left.next will point to the LRU
        # right.prev will point to the most used

    def insert(self, node):
        # we will add to the right so before the right dummy node
        prev = self.right.prev # the current previous node before right
        next = self.right # the right dummy node
        node.prev, node.next = prev, next # set our nodes prev to the old prev and the next to the right node
        next.prev = prev.next = node # now the previous node and the right dumy node both point to our new node
    
    def remove(self, node):
        # we will remove from left side which is the LRU
        prev, next = node.prev, node.next
        next.prev, prev.next = prev, next
        

    def get(self, key: int) -> int:
        if key in self.memory:
            self.remove(self.memory[key])
            self.insert(self.memory[key])
            return self.memory[key].val
        return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.memory:
            self.remove(self.memory[key])
        self.memory[key] = Node(key, value)
        self.insert(self.memory[key])
        if len(self.memory) > self.capacity:
            lru = self.left.next
            self.remove(lru)
            del self.memory[lru.key]
        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)