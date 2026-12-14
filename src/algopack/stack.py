class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def last_el(self):
        if len(self) == 0:
            raise IndexError("Стек пуст")
        return self.items[-1]

    def pop(self):
        value = self.last_el()
        del self.items[-1]
        return value

    def __len__(self):
        return len(self.items)

    def __bool__(self):
        return len(self) > 0
