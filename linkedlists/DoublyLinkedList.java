package linkedlists;

import java.util.Arrays;

public class DoublyLinkedList {
    private Node head;
    private Node tail;

    private int size;

    public DoublyLinkedList() {
        this.head = null;
        this.tail = null;
    }

    public void insertFirst(int data) {

        Node node = new Node(data);

        if (head == null) {
            head = node;
            tail = node;
        } else {
            // set the new node's next to the current head if new node is 20 and header is
            // 10
            // then [10] -> head and [20] -> node
            // node.next -> gets the next reference of 20 ie [prev] [20] [next]
            // so node.next = [10] and head = [10] and node = [20]
            // this evaluates to [20] -> [10]
            // this establishes the next node of this new node to be appended to start of
            // the list as the current head
            node.next = head;

            // set the current head's previous to the new node
            // so current head is like [prev] [10] [next]
            // therefore [20] -> [10] -> next
            // think f it like since head is the next state for the new node, the current
            // head must change to have a previous reference to the new node
            head.prev = node;

            // set the head to the new node
            // this is where we switch the head to the new node so that the new node becomes
            // the new head of the list
            head = node;

        }
        size++;
    }

    public void reverse() {

        Node currentNode = head;


        while (currentNode != null) {

            Node temp = currentNode.next; // 20 -> 30 -> 40 -> 50

            currentNode.next = currentNode.prev;// 10 -> null

            // currentNode.prev = temp; // 10 <- 20 -> 30 -> 40 -> 50
            currentNode = temp;
 
        }

        Node revesred = head;

        while (revesred != null) {

            System.out.println(revesred.data + " ");
            revesred = revesred.next;

        }

    }

    public void insertLast(int data) {

        Node node = new Node(data);

        if (tail == null && head == null) {
            head = node;
            tail = node;
        } else {

            tail.next = node;
            node.prev = tail;
            tail = node;
        }
        size++;
    }

    public void removeFirst() {
        if (head == null) {
            return;
        }

        if (head == tail) {
            head = null;
            tail = null;
            return;
        }

        head = head.next;
        head.prev = null;

        size--;
    }

    public void removeLast() {
        if (tail == null) {
            return;
        }

        if (head == tail) {
            head = null;
            tail = null;
            return;
        }

        tail = tail.prev;
        tail.next = null;
        size--;
    }

    public boolean isEmpty() {
        return head == null && tail == null;
    }

    public int size() {
        return size;
    }

    public boolean contains(int data) {

        if (head == null) {
            return false;
        }

        Node currentNode = head;

        while (currentNode != null) {

            if (currentNode.data == data) {
                return true;
            }

            currentNode = currentNode.next;
        }

        return false;
    }

    public String display() {

        Node currentNode = head;
        int position = 0;
        int[] array = new int[size];

        while (currentNode != null) {
            array[position] = currentNode.data;
            position++;
            currentNode = currentNode.next;
        }

        return Arrays.toString(array);
    }

}
