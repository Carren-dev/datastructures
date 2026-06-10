package linkedlists;


/**
 * A single linked list is a data structure made up of nodes, where each node
 * stores data and a reference to the next node in the list. The first node is
 * called the head, and the last node is called the tail. The tail's next
 * reference is null, which marks the end of the list.
 * 
 * A linked list is useful when you need a collection that can grow or shrink
 * without knowing its final size ahead of time. Unlike an array, nodes do not
 * need to be stored next to each other in memory. This makes inserting or
 * removing nodes easier because you only need to update references between
 * nodes instead of shifting many elements.
 * 
 * A singly linked list is commonly used when you mostly move forward through
 * the data, such as building queues, stacks, simple histories, playlists, or
 * chains of tasks. It is less useful when you need fast access by index,
 * because finding an item requires starting at the head and walking through
 * the list one node at a time.
 * 
 * In this implementation, the Node class represents each node, and the
 * SingleLinkedList class manages operations such as insertion and display.
 * The insert method adds a new node to the end of the list, while the display
 * method walks from the first node to the last node and prints each value.
 * 
 * This implementation shows the basic idea behind linked lists: data is stored
 * in separate nodes, and the structure is held together by references.
 */

public class SingleLinkedList {

    Node firstNode;
    Node lastNode;

    public SingleLinkedList() {
        this.firstNode = null;
        this.lastNode = null;
    }


    public void insertLast(int data) {
        // create a new instance of a node with the given data
        Node node = new Node(data);

        //check if the list is empty, if it is then set the first and last node to the new node
        if (firstNode == null) {
            firstNode = node;
            lastNode = node;
        } else {
            // if the list is not empty, set the next node of the last node to the new node and then set the last node to the new node
            lastNode.next = node;
            // update the last node to be the new node
            lastNode = node;
        }

    }


    public void insertFirst(int data) {

        Node node = new Node(data);

        if (firstNode == null) {
            firstNode = node;
            lastNode = node;
        } else {
            node.next = firstNode;
            firstNode = node;
        }
    }
    

    public void removeFirst() {

        if (firstNode == null) {
            return;
        }

        if (firstNode == lastNode) {
            firstNode = null;
            lastNode = null;
        } else {
            firstNode = firstNode.next;
        }

    }
    

    public void removeLast() {

        if (firstNode == null) {
            return;
        }

        if (firstNode == lastNode) {
            firstNode = null;
            lastNode = null;
        } else {
            Node currentNode = firstNode;
            while (currentNode.next != lastNode) {
                currentNode = currentNode.next;
            }
            currentNode.next = null;
            lastNode = currentNode;
        }

    }

    public void display() {
        Node currentNode = firstNode;
        while (currentNode != null) {
            System.out.print(currentNode.data + " ");
            currentNode = currentNode.next;
        }
    }

    
}
