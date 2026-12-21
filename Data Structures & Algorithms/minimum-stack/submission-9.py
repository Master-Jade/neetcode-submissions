class MinStack:

    def __init__(self):
        self.values = []
        self.min_val = []

    def push(self, val: int) -> None:
        self.values.append(val)
        if not self.min_val or val < self.min_val[-1]:
            self.min_val.append(val)
        else:
            self.min_val.append(self.min_val[-1])
        #print(f'stack is {self.values}')
        #print(f'min is {self.min_val}')

    def pop(self) -> None:
        #if self.min_val[-1] == self.values[-1]:
        #    self.min_val.pop()
        self.values.pop()
        self.min_val.pop()
        #print(f'stack is {self.values}')
        #print(f'min is {self.min_val}')

    def top(self) -> int:
        return self.values[-1]

    def getMin(self) -> int:
        return self.min_val[-1]
        
