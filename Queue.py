class Queue:
    def __init__(self):
        self.items = []
    items = []
    def isEmpty(self):
        return len(self.items) == 0
    def insert(self, value):
        self.items.append(value)
    def delete(self):
        if (self.isEmpty()):
            print("Queue is Empty")
        else: 
            return self.items.pop(0)

q1 = Queue()
q1.insert(10)
q1.insert(20)
q1.insert(30)
print(q1.delete())
print(q1.delete())
print(q1.delete())
print(q1.isEmpty())