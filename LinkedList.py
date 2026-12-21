class NodeLL:
    def __init__(self, info, next = None):
        self.data = info
        self.next = next

class SinglyLinkedList:
    def __init__(self, head = None):
        self.head = head
    def insertAtEnd(self, value):
        new_node = NodeLL(value)
        if self.head is None:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node
    def printLL(self):
        t1 = self.head
        while t1 != None:
            if t1.next is not None:
                print(t1.data, end = " -> ")
            else:
                print(t1.data)
            t1 = t1.next
            
        


ll1 = SinglyLinkedList()
ll1.insertAtEnd(10)
ll1.insertAtEnd(20)
ll1.insertAtEnd(30)
ll1.printLL()



class NodeDLL:
    def __init__(self, value = None):
        self.data = value
        self.next = None
        self.prev = None

        

class DoublyLL:
    def __init__(self):
        self.head = None

    def insertAtEnd(self, value):
        temp = NodeDLL(value)
        if (self.head == None):
            self.head = temp
            return
        t = self.head
        while (t.next != None):
            t = t.next
        t.next = temp
        temp.prev = t

    def insertAtBeg(self, value):
        temp = NodeDLL(value)
        if (self.head == None):
            self.head = temp
            return
        temp.next = self.head
        self.head.prev = temp
        self.head = temp


    def insertAtMid(self, value, x):
        t = self.head
        while (t.next != None):
            if (t.data == x):
                break
            else:
                t = t.next
        temp = NodeDLL(value)
        temp.next = t.next
        t.next.prev = temp
        t.next = temp
        temp.prev = t

    def printDLL(self):
        t1 = self.head
        while (t1.next != None):
            print(t1.data, end = "<--> ")
            t1 = t1.next
        print(t1.data)

    def deletionDLL(self, value):
        if (self.head == None):
            print("Linked List is empty")
            return 
        t = self.head
        if (t.data == value):
            self.head = t.next
            self.head.prev = None
            return
        
        while (t.next!= None):
            if (t.data == value):
                t.prev.next = t.next
                t.next.prev = t.prev
                return
            else:
                t = t.next
        if (t.data == value):
            t.prev.next = None
            

class NodeCLL:
    def __init__(self, value = None):
        self.data = value
        self.next = None

class CircularLL:
    def __init__(self):
        self.head = None

    def insertAtEnd(self, value):
        temp = NodeCLL(value)
        if (self.head == None):
            self.head = temp
            temp.next = self.head
            return
        t = self.head
        while (t.next != self.head):
            t = t.next
        t.next = temp
        temp.next = self.head

    def printCLL(self):
        if (self.head == None):
            print("Circular Linked List is empty")
            return
        t1 = self.head
        while (t1.next != self.head):
            print(t1.data, end = " --> ")
            t1 = t1.next
        print(t1.data)

class NodeCDLL:
    def __init__(self, value = None):
        self.data = value
        self.next = None
        self.prev = None

class CircularDLL:
    def __init__(self):
        self.head = None

    def insertAtEnd(self, value):
        temp = NodeCDLL(value)
        if (self.head == None):
            self.head = temp
            temp.next = self.head
            temp.prev = self.head
            return
        t = self.head
        while (t.next != self.head):
            t = t.next
        t.next = temp
        temp.prev = t
        temp.next = self.head
        self.head.prev = temp

    def printCDLL(self):
        if (self.head == None):
            print("Circular Doubly Linked List is empty")
            return
        t1 = self.head
        while (t1.next != self.head):
            print(t1.data, end = " <--> ")
            t1 = t1.next
        print(t1.data)