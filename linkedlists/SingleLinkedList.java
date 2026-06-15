package linkedlists;

import java.util.Arrays;

import linkedlists.models.Music;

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

    SingleNode head;
    SingleNode tail;
    int size;

    public SingleLinkedList() {
        this.head = null;
        this.tail = null;
        this.size = 0;
    }

    public void insertLast(Music data) {

        /**
         * To insert last that means we first of all set the initial starting point i.e
         * the head and then we keep adding to the tail untill we get to the last
         * element which will be
         * the tail of the linked list.
         */

        SingleNode newNode = new SingleNode(data);

        if (head == null && tail == null) {
            head = tail = newNode;
        } else {

            /**
             * because we are addint to the last item in the group that is why we always
             * reference the tail
             * while adding to the last element of the group
             */

            tail.next = newNode;
            tail = newNode;
        }

    }

    public void insertFirst(Music data) {

        /**
         * To insert first that means we first of all set the initial starting point i.e
         * the head and keep swaping the new value to be the head of the linked list
         * and grow he the list from the head of the lists
         */

        SingleNode newNode = new SingleNode(data);

        if (head == null && tail == null) {
            head = tail = newNode;
        } else {

            /**
             * because we are adding to the first item ie the head
             * the new node current next is null so we will point it to the current head
             * so that the new node show that the next item after it is the current head
             * and then we update the head to be the new node so that the new node is now
             * the head of the linked list
             */

            newNode.next = head;
            head = newNode;
        }

    }

    public void display() {

        /**
         * To display the linked list we first of all set the initial starting point i.e
         * the head and then we keep moving to the next node untill we get to the last
         * element which will be
         * the tail of the linked list.
         */

        SingleNode current = head;

        while (current != null) {
            System.out.print(current.data.title());
            if (current.next != null) {
                System.out.print(" -> ");
            } else {
                System.out.print(" -> null");
            }
            current = current.next;
        }
        System.out.println();
    }

}
