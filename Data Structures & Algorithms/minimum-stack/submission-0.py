class MinStack:

    def __init__(self):
        self.stack = []
        

    def push(self, val: int) -> None:
        minElementToLeft = (
            val if not self.stack or val < self.stack[-1][1] else self.stack[-1][1]
        )
        self.stack.append((val, minElementToLeft))
        
    def pop(self) -> None:
        self.stack.pop()[0]

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]
