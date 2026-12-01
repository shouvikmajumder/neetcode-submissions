class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        temp_stack = []
        min_element = self.stack[-1]

        while self.stack:
            current_stack_element = self.stack.pop()
            min_element = min(min_element,current_stack_element)
            temp_stack.append(current_stack_element)
        while temp_stack:
            self.stack.append(temp_stack.pop())
        
        return min_element



