class DeQueue:
    def __init__(self):
        self.items = []
    items = []
    def isEmpty(self):
        return len(self.items) == 0
    def insertAtEnd(self, value):
        self.items.append(value)
    def deleteAtFront(self):
        if (self.isEmpty()):
            print("DeQueue is Empty")
        else: 
            return self.items.pop(0)
    def insertAtFront(self, value):
        self.items.insert(0,value)
    def deleteAtEnd(self):
        if (self.isEmpty()):
            print("Queue is Empty")
        else:
            return self.items.pop()

q1 = DeQueue()
q1.insertAtEnd(10)
q1.insertAtFront(20)
q1.insertAtEnd(30)
q1.insertAtEnd(40)
q1.insertAtFront(50)

print(q1.items)
"""
print(q1.delete())
print(q1.delete())
print(q1.delete())
print(q1.isEmpty())"""