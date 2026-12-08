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


class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.items = [None] * size
        self.front = self.rear = -1

    def enqueue(self, value):
        if (self.rear + 1)% self.size == self.front:
            print("Queue is Full")
        elif self.front == -1:
            self.front = self.rear = 0
            self.items[self.rear] = value
        else:
            self.rear = (self.rear + 1) % self.size
            self.items[self.rear] = value
    def dequeue(self):
        if(self.front == -1):
            print("queue is empty")
        elif self.front == self.rear:
            print(self.items[self.front])
            self.front = self.rear = -1
        else:
            print(self.items[self.front])
            self.front = (self.front + 1)%self.size


cq = CircularQueue(5)
cq.enqueue(10)
cq.enqueue(20)
cq.enqueue(30)
cq.enqueue(40)
cq.dequeue()
cq.dequeue()
cq.dequeue()
cq.dequeue()
cq.dequeue()
cq.dequeue()



