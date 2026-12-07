class MinStack:

    def __init__(self):
        self.stack = [] # our stack
        self.minStack = [] # minStack holding 1 element which is the minimum value
        

    def push(self, value: int) -> None:
        self.stack.append(value)
        # if the minstack is empty we need to add to it, if its not empty we need to check if we should
        # replace our new value with the current value in the minStack
        # it should only replace it if the new value is less than or equal to our current value
        if not self.minStack or value <= self.minStack[-1]:
            self.minStack.append(value)
        

    def pop(self) -> None:
        # if the stack is non-empty
        if self.stack:
            val = self.stack.pop() # pop from our stack and store the popped value in val
        if val == self.minStack[-1]: # check if this val was our minimum value
            self.minStack.pop()
        

    def top(self) -> int:
        return self.stack[-1] # peek at the top of the stack
        

    def getMin(self) -> int:
        return self.minStack[-1]

        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()