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
    def search(self, data):  # Search for a node with the specified data
        current = self.head
        while current:
            if current.data == data:  # If the data is found, return True
                return True
            current = current.next
        return False  # If the data is not found, return False
    
    def search_from_end(self, data):  # Search for a node with the specified data starting from the end
        current = self.tail
        while current:
            if current.data == data:  # If the data is found, return True
                return True
            current = current.prev
        return False  # If the data is not found, return False
    
    def reverse(self):  # Reverse the doubly linked list
        if not self.head or not self.head.next:  # If the list is empty or has only one node, do nothing
            return
        current = self.head
        self.head, self.tail = self.tail, self.head  # Swap head and tail

        while current:  # Traverse the list and swap the next and prev pointers of each node
            current.prev, current.next = current.next, current.prev
            current = current.prev  # Move to the next node (which is now the previous node)
    def display_forward(self):  # Display the list from head to tail
        elements = []
        current = self.head
        while current:
            elements.append(current.data)  # Append the data of each node to the elements list
            current = current.next
            return elements  # Return the list of elements
    def display_backward(self):  # Display the list from tail to head  
        elements = []
        current = self.tail
        while current:
            elements.append(current.data)  # Append the data of each node to the elements list
            current = current.prev
        return elements  # Return the list of elements
    
    def get_size(self):  # Get the size of the list
        return self.size  # Return the size of the list
    def is_empty(self):  # Check if the list is empty
        return self.size == 0  # Return True if the list is empty, otherwise False
    def get_head(self):  # Get the head of the list
        return self.head  # Return the head of the list
    def get_tail(self):  # Get the tail of the list
        return self.tail  # Return the tail of the list
    def __str__(self):
        return " <-> ".join(str(data) for data in self.display_forward())  # Return a string representation of the list 
    def __len__(self):
        return self.size  # Return the size of the list
    def __iter__(self):  # Make the list iterable
        current = self.head
        while current:
            yield current.data  # Yield the data of each node
            current = current.next