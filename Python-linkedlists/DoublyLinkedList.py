class DoublyNode:
    def __init__(self, data):  #Initialize a node with data and next pointer
        self.data = data       # Data stores in the node
        self.prev = None 
        self.next = None
class DoublyLinkedList:        #Initialize a doubly linked list with head, tail and size
    def __init__(self):         
        self.head = None
        self.tail = None
        self.size = 0

    def append(self, data):       # Add node to the end of the list
        new_node = DoublyNode(data)  # Create a new node with the given data
        if self.head is None:         # If the list is empty, set head and tail to the new node
            self.head = new_node
            self.tail = new_node
        else:                          # Add the new node to the end of the list
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
    
    def prepend(self, data):      # Add node to the beginning of the list
        new_node = DoublyNode(data)  # Create a new node with the given data
        if self.head is None:         # If the list is empty, set head and tail to the new node
            self.head = new_node
            self.tail = new_node
        else:                          # Add the new node to the beginning of the list
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        self.size += 1
    
    def insert_at(self, index, data):  # Insert a node at a specific index
        if index < 0 or index > self.size:  # Check for valid index
            raise IndexError("Index out of bounds")
        if index == 0:                      # If inserting at the beginning
            self.prepend(data)
        elif index == self.size:             # If inserting at the end
            self.append(data)
        else:                                # Insert in the middle
            new_node = DoublyNode(data)      # Create a new node with the given data
            current = self.head
            for _ in range(index):           # Traverse to the position where the new node will be inserted
                current = current.next
            new_node.prev = current.prev     # Set the previous pointer of the new node
            new_node.next = current          # Set the next pointer of the new node
            current.prev.next = new_node     # Update the next pointer of the previous node
            current.prev = new_node          # Update the previous pointer of the current node
            self.size += 1
    
    def delete (self, data):  # Delete a node with the specified data
        current = self.head
        while current:
            if current.data == data:    # If it's the only node
                if current == self.head and current == self.tail:
                    self.head = None
                    self.tail = None    # If it's the head
                elif current == self.head:
                    self.head = self.head.next
                    self.head.prev = None  # If it's the tail
                elif current == self.tail:
                    self.tail = self.tail.prev
                    self.tail.next = None   # If it's in the middle
                else:
                    current.prev.next = current.next
                    current.next.prev = current.prev
                self.size -= 1
                return True
            current = current.next
        raise ValueError("Data not found")
    
    def delete_at(self, index):  # Delete a node at a specific index
        if index < 0 or index >= self.size:  # Check for valid index
            raise IndexError("Index out of bounds")
        if index == 0:                       # If deleting the first node
            deleted_data = self.head.data
            if self.head == self.tail:       # If there's only one node
                self.head = None
                self.tail = None
            else:                            # If there are more nodes
                self.head = self.head.next
                self.head.prev = None
            self.size -= 1
            return deleted_data
        elif index == self.size - 1:         # If deleting the last node
            deleted_data = self.tail.data
            self.tail = self.tail.prev
            self.tail.next = None
            self.size -= 1
            return deleted_data
        else:                                # If deleting a middle node
            current = self.head
            for _ in range(index):           # Traverse to the node to be deleted
                current = current.next
            deleted_data = current.data
            current.prev.next = current.next # Update the pointers to skip the node being deleted
            current.next.prev = current.prev
            self.size -= 1
            return deleted_data