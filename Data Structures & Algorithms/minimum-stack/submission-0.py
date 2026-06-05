class MinStack:

    def __init__(self):
        self.stack_list = []

    def push(self, val: int) -> None:
        self.stack_list.append(val)

    def pop(self) -> None:
        self.stack_list.pop()

    def top(self) -> int:
        return self.stack_list[-1]

    def getMin(self) -> int:
        min_element = self.stack_list.pop()
        tmp = []
        tmp.append(min_element)
        while len(self.stack_list):
            current_element = self.stack_list.pop()
            min_element = min(min_element, current_element)
            tmp.append(current_element)
        
        while len(tmp):
            self.stack_list.append(tmp.pop())
        return min_element
