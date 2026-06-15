import linkedlists.DoublyLinkedList;
import linkedlists.SingleLinkedList;
import linkedlists.models.Music;

public class Main {
    public static void main(String[] args) {

        SingleLinkedList singleLinkedList = new SingleLinkedList();
        singleLinkedList.insertLast(new Music("Song 1", "Artist 1", 180));
        singleLinkedList.insertLast(new Music("Song 2", "Artist 2", 200));
        singleLinkedList.insertLast(new Music("Song 3", "Artist 3", 220));
        singleLinkedList.insertLast(new Music("Song 4", "Artist 4", 240)); 
        singleLinkedList.insertFirst(new Music("Song 0", "Artist 0", 160));
        singleLinkedList.insertFirst(new Music("Song 5", "Artist 4", 240));
        singleLinkedList.insertFirst(new Music("Song 6", "Artist 4", 240));
        singleLinkedList.insertFirst(new Music("Song 7", "Artist 4", 240)); 
        singleLinkedList.display();

    }
}
