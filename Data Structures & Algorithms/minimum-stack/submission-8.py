class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack_val = []

    def push(self, val: int) -> None:
        self.stack.append(val)

        min_stack_val = self.min_stack_val[-1] if self.min_stack_val else val
        min_val = min(val, min_stack_val)

        
        self.min_stack_val.append(min_val)

    def pop(self) -> None:
        self.stack.pop()
        self.min_stack_val.pop()
        
    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack_val[-1]

