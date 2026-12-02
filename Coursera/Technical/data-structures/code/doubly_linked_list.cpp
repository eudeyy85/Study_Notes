#include <iostream>                                // lets us print to the screen
using namespace std;                               // so we can write cout, not std::cout

struct Node {                                      // one box in the list
    int value;                                     // the number stored in this node
    Node* next;                                    // pointer to the next node
    Node* prev;                                    // pointer to the previous node
};                                                 // end of Node

class DoublyLinkedList {                           // the whole list
    Node* head = nullptr;                          // points to the first node
    Node* tail = nullptr;                          // points to the last node

public:                                            // everything below can be used from outside

    void pushBack(int val) {                       // add a value at the end
        Node* newNode = new Node();                // make a new node in memory
        newNode->value = val;                      // put the value inside the node
        newNode->next = nullptr;                   // last node has nothing after it
        if (tail == nullptr) {                     // check if the list is empty
            newNode->prev = nullptr;               // first node has nothing before it
            head = tail = newNode;                 // this node is head and tail
        } else {                                   // list already has nodes
            tail->next = newNode;                  // old tail points to the new node
            newNode->prev = tail;                  // new node points back to old tail
            tail = newNode;                        // new node becomes the tail
        }                                          // end of if-else
    }                                              // end of pushBack

    void popBack() {                               // remove the last node
        if (tail == nullptr) return;               // empty list, nothing to remove
        if (head == tail) {                        // only one node in the list
            delete tail;                           // free that node
            head = tail = nullptr;                 // list is now empty
        } else {                                   // more than one node
            Node* prevNode = tail->prev;           // remember the second-last node
            prevNode->next = nullptr;              // it becomes the last, so no next
            delete tail;                           // free the old last node
            tail = prevNode;                       // move tail to the new last node
        }                                          // end of if-else
    }                                              // end of popBack

    void addBefore(Node* node, int val) {          // insert a value before a given node
        if (node == nullptr) return;               // no node given, so stop
        Node* newNode = new Node();                // make a new node in memory
        newNode->value = val;                      // put the value inside the node
        newNode->prev = node->prev;                // new node copies the old previous link
        newNode->next = node;                      // new node points forward to the given node
        if (node->prev != nullptr) {               // check if there is a node before it
            node->prev->next = newNode;            // that node now points to the new node
        } else {                                   // given node was the head
            head = newNode;                        // new node becomes the head
        }                                          // end of if-else
        node->prev = newNode;                      // given node points back to the new node
    }                                              // end of addBefore

    void pushFront(int val) {                      // add a value at the start
        Node* newNode = new Node();                // make a new node in memory
        newNode->value = val;                      // put the value inside the node
        newNode->prev = nullptr;                   // first node has nothing before it
        if (head == nullptr) {                     // check if the list is empty
            newNode->next = nullptr;               // no node after it either
            head = tail = newNode;                 // this node is head and tail
        } else {                                   // list already has nodes
            newNode->next = head;                  // new node points to the old head
            head->prev = newNode;                  // old head points back to new node
            head = newNode;                        // new node becomes the head
        }                                          // end of if-else
    }                                              // end of pushFront

    void popFront() {                              // remove the first node
        if (head == nullptr) return;               // empty list, nothing to remove
        if (head == tail) {                        // only one node in the list
            delete head;                           // free that node
            head = tail = nullptr;                 // list is now empty
        } else {                                   // more than one node
            Node* nextNode = head->next;           // remember the second node
            nextNode->prev = nullptr;              // it becomes the first, so no prev
            delete head;                           // free the old first node
            head = nextNode;                       // move head to the new first node
        }                                          // end of if-else
    }                                              // end of popFront

    Node* getHead() {                              // let outside code get the first node
        return head;                               // give back the head pointer
    }                                              // end of getHead

    void print() {                                 // show all values from start to end
        Node* cur = head;                          // start at the first node
        while (cur != nullptr) {                   // keep going until the end
            cout << cur->value << " ";             // print this node's value
            cur = cur->next;                       // move to the next node
        }                                          // end of while
        cout << endl;                              // go to a new line
    }                                              // end of print

    ~DoublyLinkedList() {                          // destructor: runs when the list is destroyed
        while (head != nullptr) {                  // while there are still nodes
            popFront();                            // remove the first node each time
        }                                          // end of while
    }                                              // end of destructor
};                                                 // end of DoublyLinkedList

int main() {                                       // program starts here
    DoublyLinkedList list;                         // make an empty list
    list.pushBack(10);                             // list: 10
    list.pushBack(20);                             // list: 10 20
    list.pushFront(5);                             // list: 5 10 20
    list.addBefore(list.getHead(), 1);             // list: 1 5 10 20
    list.print();                                  // prints: 1 5 10 20
    list.popBack();                                // list: 1 5 10
    list.popFront();                               // list: 5 10
    list.print();                                  // prints: 5 10
    return 0;                                      // program ended OK
}                                                  // end of main