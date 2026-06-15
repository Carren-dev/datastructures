package linkedlists;

import linkedlists.models.Music;

public class Node {
    Music data;
    Node next;
    Node prev;

    public Node(Music data) {
        this.data = data;
        this.next = null;
        this.prev = null;
    }
}