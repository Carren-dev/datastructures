from Node import Node

class SinglyLinkedList:        # A singly linked list implementation with Python
    
    def __init__(self):         # Initialize an empty linkedlist
        self.head = None
        self.size = 0
        
    def append(self, data):     # Add a node with given data to the end of the list
        new_node = Node(data)   # Create a new node with the given data
        if not self.head:       # If the list is empty, set the new node as the head
            self.head = new_node
        else:                   # Otherwise, traverse to the end and add the new node
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self.size += 1
    
    def prepend(self, data):    # Add a node with the given data to the beginning of the list
        new_node = Node(data)   # Create a new node with the given data
        new_node.next = self.head  # Set the new node's next pointer to the current head
        self.head = new_node    # Update the head to the new node
        self.size += 1
    
    def insert_at(self, index, data):           # Insert a node with the given data at the specified index
        if index < 0 or index > self.size:       # Check if the index is valid
            raise IndexError("Index out of range")
        
        if index == 0:          # If inserting at the beginning, use prepend
            self.prepend(data)
            return
        
        new_node = Node(data)   # Create a new node with the given data
        current = self.head
        
        for i in range(index - 1):  # Traverse to the node before the insertion point
            current = current.next
        
        new_node.next = current.next  # Adjust pointers to insert the new node
        current.next = new_node
        self.size += 1
    
    def delete(self, data):          # Delete the first occurrence of a node with the given data
        if not self.head:       # If the list is empty, nothing to delete
            return False

        if self.head.data == data:  # If the head node contains the data, update the head
            self.head = self.head.next
            self.size -= 1
            return True

        current = self.head
        while current.next:     # Traverse the list to find the node with the data
            if current.next.data == data:
                current.next = current.next.next  # Remove the node by adjusting pointers
                self.size -= 1
                return True
            current = current.next

        return False
    
    def search(self, data):        # Search for a value in a list
        current = self.head
        while current:         
            if current.data == data:
                return True            # Returns bool: true if found, false if not
            current = current.next
        return False            
    
    def display(self):             # Display the linked list elements
        elements = []
        current = self.head
        while current:
            elements.append(current.data)
            current = current.next
        return elements
    def get_size(self):                # Return the size of the linked list
        return self.size
    def is_empty(self):              # Check if the linked list is empty
        return self.size == 0
    def __str_(self):                     # Return a string representation of the linked list
        return  " -> ".join(map(str,self.display()))

    