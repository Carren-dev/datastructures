import linkedlists.DoublyLinkedList;
import linkedlists.SingleLinkedList;

public class Main {
    public static void main(String[] args) {

        int[] array = { 10, 20, 30, 40, 50 };

        DoublyLinkedList list = new DoublyLinkedList();

        for (int value : array) {
            list.insertLast(value);
        }

        list.reverse();

        System.out.println("The list is: " + list.display());
        // System.out.println("Reverse list: " + list.reverse());
        System.out.println("Size of list: " + list.size());
        System.out.println("is Empty ? " + list.isEmpty());
        System.out.println("Contains 30 ? " + list.contains(30));
    }
}