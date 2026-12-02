class MyQueue:

    def __init__(self):
        self.q1=[]
        self.q2=[]

    def push(self, x: int) -> None:
            self.q2.append(x)
            
    def pop(self) -> int:
        while self.q2:
            self.q1.append(self.q2.pop())
        
        front = self.q1.pop()
        
        while self.q1:
            self.q2.append(self.q1.pop())
            
        return front
            
    def peek(self) -> int:
        while self.q2:
            self.q1.append(self.q2.pop())
            
        front = self.q1[-1]  # Only accesses the top of the stack
        
        while self.q1:
            self.q2.append(self.q1.pop())
            
        return front
    def empty(self) -> bool:
        return len(self.q2)==0


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()