class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
node1 = Node('Buksan mo by Willie Revillame')
head = node1

def insertNodeAtTheBeginning(data):
    global head
    newNode = Node(data)

    if(head == None):
        head = newNode
    else:
        newNode.next = head
        head = newNode
node1 = Node('Buksan mo by Willie Revillame')
head = node1

def traverseLinkedList():
    current = head
    while(current):
        print(current.data, end=" -> ")
        current = current.next

insertNodeAtTheBeginning('Ale by The Bloomfields')
insertNodeAtTheBeginning('Paraluman by Adie')
insertNodeAtTheBeginning('Mahika by Adie')


def insertNodeAtTheEnd(data):
    newNode = Node(data)
    global head
    if(head == None):
        head = newNode
    else:
        current = head
        while(current.next != None):
            current = current.next
        current.next = newNode

insertNodeAtTheEnd('Bulong by December Avenue')
insertNodeAtTheEnd('Huling El Bimbo by Eraserheads')


def insertNodeAtTheGivenNode(data, node):
    global head
    newNode = Node(data)

    if(head == None):
        head = newNode
    else:
        current = head
        prev = None

        while(current != None and current.data != node):
            prev = current
            current = current.next

        if(current == None):
            print("The node does not exist")
            return

        newNode.next = current
        prev.next = newNode

insertNodeAtTheGivenNode('Power of Love by Celine Dione', 'Bulong by December Avenue')
insertNodeAtTheGivenNode('Sayo by Silent Sanctuary', 'Buksan mo by Willie Revillame')
traverseLinkedList()