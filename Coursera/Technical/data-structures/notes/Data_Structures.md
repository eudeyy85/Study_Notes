**Data Structures**

**MODULE 1 \[Basis Data Structure\]**

**1.** **Arrays and Linked Lists - Arrays**

- Array is a contiguous block of memory with equal-sized elements.

- Elements are indexed by contiguous integers, often starting at 0 or 1.

- Arrays allow constant time (O(1)) access to any element by index.

- Address of element i = base address + element size \* (i -
  first_index).

- Multi-dimensional arrays use row-major or column-major ordering.

- Adding/removing at the end of an array is O(1).

- Adding/removing at the beginning or middle is O(n) because elements
  must be shifted.

- Arrays are good for fast access but costly for insertions/deletions
  except at the end.

KEY TERMS:

- Array - contiguous memory with equal-sized elements indexed by
  integers.

- Random access - ability to access any element in constant time.

- Row-major ordering - elements stored row by row.

- Column-major ordering - elements stored column by column.

- O(1) - constant time operation.

- O(n) - linear time operation, depends on number of elements.

**2.** **Linked Lists**

- Linked lists are like chains of nodes. Each node has data and a
  pointer to the next node.

- Head pointer points to the first node. Last node points to nil (no
  next node).

- Operations: PushFront (add front), TopFront (return front), PopFront
  (remove front), PushBack (add end), TopBack (return end), PopBack
  (remove end).

- Without tail pointer, PushBack, TopBack, PopBack take O(n) time
  because you must walk the list.

- With tail pointer, PushBack and TopBack are O(1), but PopBack is still
  O(n).

- Adding before a node is O(n) because you must find the previous node.

- Adding after a node is O(1) because you have the node pointer.

- Checking if list is empty is simple: head == nil.

KEY TERMS:

- Node - contains key (data) and next pointer. Example: node with key 7
  points to node with key 10.

- Head pointer - points to first node in list.

- Tail pointer - points to last node in list.

- PushFront - add node at front.

- PopFront - remove node from front.

- PushBack - add node at end.

- PopBack - remove node from end.

- O(1) - constant time operation.

- O(n) - operation time grows with list size.

DEMO STEPS:

1\. PushFront 26 to list 7-\>10-\>4-\>13

- Create node with 26

- Set new node next to old head (7)

- Update head to new node (26)

- List: 26-\>7-\>10-\>4-\>13

2.  PopFront from list 26-\>7-\>10-\>4-\>13

- Update head to head next (7)

- Remove old head (26)

- List: 7-\>10-\>4-\>13

3.  PushBack 8 to list 7-\>10-\>4-\>13 (no tail pointer)

- Walk from head to last node (13)

- Add new node with 8 after 13

- List: 7-\>10-\>4-\>13-\>8

4.  PushBack 8 with tail pointer

- Create node with 8

- Update tail next to new node

- Update tail to new node

- List: 7-\>10-\>4-\>13-\>8

**3.** **Doubly Linked Lists and Their Operations**

- Doubly linked lists have two pointers per node: next and previous.

- This allows moving forward and backward through the list.

- Pop back operation is O(1) because we can update tail to previous
  node.

- Adding before a node is easier with previous pointers.

- Singly linked lists have costly operations at the back without a tail
  pointer.

- Arrays allow random access, linked lists do not.

- Linked lists are good for constant time insertions/removals at front
  and back.

- Finding an element in a linked list is O(n), unlike arrays which are
  O(1).

KEY TERMS:

- Doubly linked list - a list where each node points to next and
  previous nodes. Example: node 10 points next to 4 and previous to 7.

- Pop back - removing the last element of the list.

- Tail pointer - pointer to the last node in the list.

- Next pointer - pointer to the next node.

- Previous pointer - pointer to the previous node.

- O(1) operation - constant time operation.

- O(n) operation - operation time grows linearly with list size.

**Q.**

1.  What pointers does a doubly linked list node have? Ans: next and
    previous pointers.

2.  Why is pop back O(1) in a doubly linked list? Ans: Because tail
    points to last node and we can access previous node directly.

3.  How do you add a node before another node in a doubly linked list?
    Ans: Update new node's prev to node's prev, next to node, update
    previous node's next to new node, and node's prev to new node.

4.  What is the time complexity to find an element in a linked list?
    Ans: O(n), linear time.

5.  How does a doubly linked list differ from an array in terms of
    access? Ans: Linked list has no random access; arrays have O(1)
    random access

**4.** **Stacks**

- Stack is an abstract data type with operations: push, top, pop, and is
  empty.

- Think of a stack like a pile of books: add or remove only from the
  top.

- Example problem: check if brackets in a string are balanced using a
  stack.

- Push opening brackets onto the stack; pop and match when closing
  brackets appear.

- If stack is empty when popping or brackets don't match, string is not
  balanced.

- After processing all characters, stack must be empty for balanced
  brackets.

- Stacks can be implemented with arrays or linked lists.

- Arrays have fixed max size but O(1) operations; linked lists have no
  size limit but use extra memory for pointers.

KEY TERMS:

- Stack - data structure where last added item is first removed.
  Example: books stacked on top of each other.

- Push - add an item to the top of the stack.

- Pop - remove and return the top item from the stack.

- Top - look at the top item without removing it.

- IsEmpty - check if stack has no items.

- Balanced brackets - every opening bracket has a matching closing
  bracket in correct order.

**Q.**

1.  What operations does a stack support?  
    Ans: Push, pop, top, and is empty.

2.  2\. How does a stack help check balanced brackets?  
    Ans: Push opening brackets, pop and match with closing brackets.

3.  What happens if you pop from an empty stack in the bracket
    problem?  
    Ans: It means brackets are not balanced.

4.  What is the difference between stack implementation with arrays and
    linked lists?  
    Ans: Arrays have fixed size, linked lists do not but use extra
    memory.

5.  Why must the stack be empty after processing all characters in the
    balanced brackets problem?  
    Ans: Because all opening brackets must have matching closing
    brackets.

**5.** **Queues**

- Queue is like a line where first person in line is served first
  (FIFO).

- Enqueue adds a key to the back of the queue.

- Dequeue removes and returns the key from the front of the queue.

- Queue is different from stack which is LIFO (last in, first out).

- Queue can be implemented using linked list with head and tail
  pointers.

- Enqueue uses PushBack on linked list; Dequeue uses TopFront and
  PopFront.

- Queue can also be implemented using a circular array with read and
  write indexes.

- Circular array queue has fixed size and uses wrap-around for indexes.

KEY TERMS:

- Queue - abstract data type with FIFO order. Example: people waiting in
  line.

- Enqueue - add key to back of queue. Example: add (a), then (b).

- Dequeue - remove key from front of queue. Example: remove (a) first.

- FIFO - first in, first out. Example: queue order.

- Circular array - array used as a ring buffer for queue. Example:
  indexes wrap around.

- Head pointer - points to front of linked list queue.

- Tail pointer - points to end of linked list queue.

QUESTIONS:

1\. What is the main difference between a queue and a stack? Ans: Queue
is FIFO, stack is LIFO. 2. How does Enqueue work in a linked list queue?
Ans: Adds element to the tail using PushBack. 3. Why is a circular array
used for queue implementation? Ans: To make Enqueue and Dequeue O(1) and
reuse space.

4\. What happens if you try to Enqueue in a full circular array queue?
Ans: It causes an error because no space left.

5\. How do you check if a queue is empty? Ans: Check if head is nil in
linked list or read equals write in array.

**6.** **Trees**

- Trees show structure and hierarchy.

- Example: Sentence "I ate the cake" has a syntax tree with S
  (sentence), noun phrase, verb phrase.

- Expression tree example: 2sin(3z-7) shows order of operations.

- Trees show hierarchy like geography (world, countries, states,
  cities).

- Trees represent code with abstract syntax trees (while loop example).

- Binary search trees have at most two children; left child smaller,
  right child larger.

- Tree terms: root, child, parent, ancestor, descendant, sibling, leaf,
  interior node, level, height.

- Trees can be empty or have nodes with keys and children.

- Forest is a collection of trees.

- Recursive functions can calculate tree height and size.

KEY TERMS:

- Tree - a structure with nodes and children. Example: Les with children
  Cathy and Sam.

- Root - top node of a tree. Example: Fred in a tree.

- Child - node below a parent. Example: Kate is child of Fred.

- Parent - node above a child. Example: Fred is parent of Kate.

- Ancestor - parent or parent's parent. Example: Sam's ancestors are
  Kate and Fred.

- Descendant - child or child's child. Example: Fred's descendants are
  all other nodes.

- Sibling - nodes with same parent. Example: Kate, Sally, Jim are
  siblings.

- Leaf - node with no children. Example: Sam, Hugh.

- Interior node - node with children. Example: Kate, Fred.

- Level - distance from root plus one. Example: Fred level 1, Kate level
  2.

- Height - max depth to farthest leaf. Example: Fred height 3.

- Forest - collection of trees.

QUESTIONS:

1\. What is a tree in computer science? Ans: A structure with nodes,
each having a key and list of child trees.

2\. What is a binary search tree property? Ans: Left child nodes are
smaller or equal, right child nodes are larger.

3\. Define leaf and interior node. Ans: Leaf has no children; interior
node has children.

4\. How do you calculate the height of a tree? Ans: Height is 1 plus max
height of children; 0 if tree is empty.

5\. What is a forest? Ans: A collection of trees.

**7.Walking a Tree (Tree Traversals)**

- Trees have nodes and children; we often want to visit nodes in a
  certain order.

- Depth-first search (DFS) visits one subtree fully before siblings.

- Breadth-first search (BFS) visits all nodes at one level before the
  next.

- In-order traversal (DFS) is for binary trees: left child, node, right
  child.

- Pre-order traversal (DFS) visits node first, then children.

- Post-order traversal (DFS) visits children first, then node.

- BFS uses a queue; DFS often uses recursion or a stack.

- Example tree nodes: Les, Cathy, Alex, Frank, Sam, Nancy, Violet, Tony,
  Wendy.

KEY TERMS:

- Tree - data structure with nodes and children. Example: binary search
  tree.

- Depth-first search (DFS) - traverse one subtree fully before siblings.

- Breadth-first search (BFS) - traverse all nodes at one level before
  next.

- In-order traversal - left child, node, right child. Example: prints
  sorted nodes.

- Pre-order traversal - node first, then children.

- Post-order traversal - children first, then node.

- Queue - data structure for BFS, first in first out.

- Stack - data structure used implicitly in recursion or explicitly for
  DFS.

QUESTIONS:

> 1\. What is the difference between DFS and BFS?  
> Ans: DFS goes deep into one subtree before siblings; BFS visits all
> nodes at one level before next.

2.  How does in-order traversal work in a binary tree?  
    Ans: Traverse left child, print node, then traverse right child.

3.  What data structure does BFS use?  
    Ans: BFS uses a queue.

4.  When is post-order traversal useful?  
    Ans: When you want to process children before the node, like
    deleting a tree.

5.  Why is in-order traversal only defined for binary trees?  
    Ans: Because it depends on left and right child order, which is
    unclear with more than two children.

**MODULE 2 \[Dynamic Arrays and Amortized Analysis\]**

**1.** **Dynamic Arrays and Amortized Analysis**

- Static arrays have fixed size, decided at compile time.

- Dynamic arrays can change size during runtime by using a pointer to a
  dynamically allocated array.

- When the array is full, allocate a bigger array, copy old elements,
  delete old array, update pointer.

- Operations: Get(index), Set(index, value), PushBack(value),
  Remove(index), Size().

- Get and Set are constant time O(1).

- PushBack is usually O(1), but worst case O(n) when resizing.

- Remove is O(n) because elements shift.

- Resizing doubles capacity to reduce wasted space and copying
  frequency.

KEY TERMS:

- Static array - fixed size array decided before running program.

- Dynamic array - array that can grow by allocating new bigger arrays.

- Capacity - total size of allocated array.

- Size - number of elements currently stored.

- PushBack - add element at the end.

- Amortized analysis - average cost of operations over time.

QUESTIONS:

1.  What happens when a dynamic array is full and you try to add an
    element?  
    Ans: A new bigger array is allocated, old elements copied, old array
    deleted, pointer updated.

2.  What is the time complexity of Get operation in a dynamic array?  
    Ans: O(1) constant time.

3.  Why do we double the capacity when resizing?  
    Ans: To reduce the number of times resizing happens and balance
    space wasted.

4.  What is the difference between static and dynamic arrays?  
    Ans: Static arrays have fixed size; dynamic arrays can grow during
    runtime.

5.  What is amortized analysis in context of dynamic arrays?  
    Ans: It studies average cost of operations like PushBack over many
    calls, showing most are O(1).

**2.** **Amortized Analysis and Aggregate Method**

- Amortized analysis looks at the total worst case for a sequence of
  operations, not just one operation.

- Some operations are cheap, some are expensive; worst case for one
  operation can overstate total cost.

- Example: Dynamic array resizing happens only when capacity is full;
  most insertions are constant time.

- Amortized cost = total cost of n operations divided by n.

- Example: Buying a car for \$6000 lasting 5 years; amortized monthly
  cost is \$100, worst case monthly cost is \$6000 once.

- Aggregate method calculates amortized cost by summing all actual costs
  and dividing by n.

- For dynamic array push back: cost of each insertion is 1 (writing
  element).

- Resize happens when previous insertion fills capacity (power of 2).

- Total cost = n (for insertions) + sum of powers of 2 up to n-1 (for
  resizes).

- Sum of powers of 2 up to n is about 2n, so total cost is O(n).

- Amortized cost per insertion is O(1), worst case for one insertion is
  O(n).

KEY TERMS:

- Amortized cost - average cost per operation over a sequence. Example:
  \$100/month for car instead of \$6000 once.

- Dynamic array - array that doubles size when full.

- Resize - operation to increase array capacity.

- Aggregate method - sum all costs and divide by number of operations.

- Power of 2 - numbers like 1, 2, 4, 8, 16, used for resizing points.

QUESTIONS:

1.  What is amortized cost? Ans: Average cost per operation over many
    operations.

2.  When does a dynamic array resize? Ans: When the array is full, at
    sizes that are powers of 2.

3.  Why is amortized cost better than worst case cost for sequences?
    Ans: It gives a balanced average cost, not overstating total cost.

4.  What is the total cost of n insertions in a dynamic array using
    aggregate method? Ans: O(n), including insertions and resizes.

5.  What is the amortized cost of a single insertion in a dynamic array?
    Ans: O(1), constant time on average.

**3.** **Banker's Method for Amortized Analysis**

- Banker's Method charges extra for cheap operations to save for
  expensive ones.

- Tokens represent saved cost, stored conceptually in the data
  structure.

- Example: Dynamic array PushBack operation charged 3 tokens each time.

- 1 token pays for actual insertion, 2 tokens saved for future resizing.

- Tokens placed on new item and one prior item to pay for moving
  elements later.

- When resizing, saved tokens pay for moving old elements to new array.

- Amortized cost per PushBack is O(1), with a charge of 3 tokens each
  time.

- Tokens are mental accounting, not physically stored in the array.

KEY TERMS:

- Banker's Method - Amortized analysis charging extra on cheap
  operations to save for expensive ones. Example: charging 3 tokens per
  PushBack.

- Token - Conceptual saved cost used to pay for future expensive
  operations. Example: token on array elements to pay for moving during
  resize.

- PushBack - Operation adding an element to the end of a dynamic array.
  Example: inserting 'a', 'b', 'c', etc.

- Resize - Allocating a bigger array and moving elements when capacity
  is full. Example: doubling array size when full.

DEMO STEPS: 1. Start with empty array size 0, capacity 0.

- PushBack(a): allocate array size 1, insert 'a', put 1 token on 'a',
  waste 1 token.

2.  PushBack(b): no space, allocate bigger array, move 'a' using token
    on 'a', insert 'b', put tokens on 'b' and 'a'.

3.  PushBack(c): allocate bigger array, move 'a' and 'b' using tokens,
    insert 'c', put tokens on 'c' and 'a'.

4.  PushBack(d): no resize needed, insert 'd', put tokens on 'd' and
    'b'.

5.  PushBack(e): resize, move 'a', 'b', 'c', 'd' using tokens, insert
    'e', put tokens on 'e' and 'c'.

QUESTIONS:

1\. What is the Banker's Method in amortized analysis? Ans: Charging
extra on cheap operations to save for expensive ones using tokens.

2\. How many tokens are charged per PushBack in the example? Ans: Three
tokens per PushBack.

3\. What do tokens represent in this method? Ans: Saved cost to pay for
future expensive operations like resizing.

4\. Why is the amortized cost of PushBack O(1)? Ans: Because tokens
saved during cheap operations pay for costly resizing later.

5\. Are tokens physically stored in the array? Ans: No, tokens are
conceptual for analysis only.

**4.** **Physicist's Method for Amortized Analysis**

- Physicist's method uses a potential function to assign potential
  energy to data structure states.

- Potential function maps data structure state to a non-negative
  integer; initial potential is zero.

- Amortized cost = actual cost + change in potential (after - before
  operation).

- If actual cost is small, potential increases to save for future work;
  if large, potential decreases to pay for work.

- Sum of amortized costs ≥ sum of actual costs due to potential
  cancellations.

- Example: Dynamic array push back operation with potential = 2 \*
  size - capacity.

- Without resize, amortized cost = 3; with resize, amortized cost also =
  3.

- Physicist's method confirms amortized cost of push back is constant
  (3).

KEY TERMS:

- Potential function - assigns potential energy to data structure state.
  Example: phi(h) = 2 \* size - capacity.

- Amortized cost - actual cost plus change in potential. Example: c_t +
  phi(h_t) - phi(h_t-1).

- Resize - doubling capacity when array is full. Example: capacity
  doubles from k to 2k.

- Dynamic array - array that grows by resizing when full.

QUESTIONS:

1\. What is the initial potential of a data structure in physicist's
method? Ans: Zero.

2\. How is amortized cost calculated in physicist's method? Ans: Actual
cost plus change in potential.

3\. Why does the sum of amortized costs provide a lower bound on actual
costs? Ans: Because potentials cancel out except first and last, and
potentials are non-negative.

4\. What potential function is used for dynamic arrays in the example?
Ans: phi(h) = 2 \* size - capacity.

5\. What is the amortized cost of push back operation with resizing?
Ans: 3.

**MODULE 3 \[Priority Queues and Disjoint Sets\]**

**1.Priority Queues**

- Priority queue is a data structure like a queue but with priorities.

- Normal queue has PushBack(e) to add at end and PopFront() to remove
  from front.

- Priority queue has Insert to add elements and ExtractMax to remove
  element with highest priority.

- Elements are stored in a bag, no fixed order like beginning or end.

- Example: Insert 5, 7, 1, 4; ExtractMax returns 7 first, then 5, then
  4.

- Extra operations: Remove specific element, GetMax to see max without
  removing, ChangePriority to change priority.

- Priority queues used in algorithms like Dijkstra, Prim, Huffman, and
  Heap sort.

- Heap sort uses priority queue to sort in-place with time n log n.

KEY TERMS:

- Priority queue - data structure with Insert and ExtractMax operations.
  Example: jobs with priorities.

- Insert - add element to priority queue.

- ExtractMax - remove element with highest priority.

- GetMax - see highest priority element without removing.

- ChangePriority - change priority of an element.

- Heap sort - sorting algorithm using priority queue.

QUESTIONS:

1\. What operations does a priority queue support? Ans: Insert and
ExtractMax.

2\. How is a priority queue different from a normal queue? Ans: No fixed
order, elements have priorities.

3\. Name one algorithm that uses priority queues. Ans: Dijkstra's
algorithm.

4\. What does ExtractMax do? Ans: Removes element with highest priority.

5\. What extra operations might a priority queue support? Ans: Remove
element, GetMax, ChangePriority.

**2.** **Efficient Implementation of Priority Queues - Problems with
Naive Implementations**

- Naive priority queue can be stored in an unsorted array or doubly
  linked list.

- Inserting a new element in unsorted array or list is easy and takes
  constant time.

- Extracting the maximum element in unsorted array or list takes linear
  time because we must scan all elements.

- Keeping the array sorted makes extracting max constant time, but
  insertion takes linear time due to shifting elements.

- Binary search can find the insertion position in logarithmic time, but
  shifting elements is still linear time.

- Using a sorted doubly linked list makes insertion constant time
  because only pointers change.

- Finding the right position in a list is linear time because binary
  search is not possible.

- Conclusion: Using arrays or lists, either insert or extract max takes
  linear time.

KEY TERMS:

- Priority queue - a data structure where elements have priorities, and
  max element is extracted.

- Unsorted array/list - elements are not in order, insertion is easy,
  extract max is slow.

- Sorted array - elements are in order, extract max is fast, insertion
  is slow due to shifting.

- Doubly linked list - list where each element points to previous and
  next, insertion in middle is constant time.

- Binary search - fast search method for sorted arrays, not possible on
  lists.

DEMO STEPS:

1\. Insert 7 into unsorted array/list:

- Append 7 at the end.

- Previous element of 7 is 2, no next element.

2.  Extract max from unsorted array/list:

- Scan all elements to find max.

- Takes linear time O(n).

3.  Insert 7 into sorted array:

- Use binary search to find position between 3 and 9.

- Shift elements 16, 10, 9 to the right.

- Insert 7 in the vacant position.

- Insertion takes linear time due to shifting.

4.  Insert 7 into sorted doubly linked list:

- Find position between 3 and 9 (linear time).

- Change four pointers to insert 7.

- Insertion is constant time after position found.

QUESTIONS:

1\. What is the time complexity of inserting into an unsorted array
priority queue? Ans: Constant time O(1).

2\. Why does extracting max from an unsorted list take linear time? Ans:
Because we must scan all elements to find the max.

3\. How does binary search help in sorted arrays? Ans: It finds the
insertion position in logarithmic time.

4\. Why is insertion in a sorted doubly linked list constant time? Ans:
Because only pointers need to be changed.

5\. What is the main drawback of using a sorted list for priority
queues? Ans: Finding the insertion position takes linear time.

**3.Binary Heaps in Full Detail**

- Binary heap is a common way to implement a priority queue.

- Max binary heap is a binary tree where each node has 0, 1, or 2
  children.

- Property: value of each node is at least the value of its children.

- This means for any edge, the top node's value is at least the bottom
  node's value.

- Example of a max binary heap satisfies this property on all edges.

- Example of a binary tree that is not a max binary heap has edges
  violating this property.

- Violations occur when a parent node's value is less than a child's
  value.

- Example violation: parent value 10, child value 25.

KEY TERMS:

- Binary heap - a binary tree used for priority queues.

- Max binary heap - binary heap where parent node value ≥ children node
  values.

- Edge - connection between two nodes in a tree.

- Priority queue - data structure where elements are processed by
  priority.

DEMO STEPS:

1\. Start with a binary tree.

2\. Check each edge to see if parent node value ≥ child node value.

3\. If all edges satisfy this, it is a max binary heap.

4\. If any edge violates this, it is not a max binary heap.

QUESTIONS:

1\. What is a max binary heap? Ans: A binary tree where each node's
value is at least the value of its children.

2\. How do you check if a binary tree is a max binary heap? Ans: Check
all edges to ensure parent node value ≥ child node value.

3\. What happens if a parent node value is less than a child node value?
Ans: The tree is not a max binary heap.

4\. How many children can a node have in a binary heap? Ans: Zero, one,
or two children.

5\. Why is a binary heap used? Ans: To implement a priority queue
efficiently.

5.  **Basic Operations**

- Max heap property: parent node value \>= child node values.

- Maximum value is always at the root.

- GetMax operation returns root value in constant time.

- Insert new element at a leaf, then sift up to fix heap property.

- Sift up swaps new element with parent if new element is larger.

- Extract max replaces root with a leaf, then sifts down to fix heap.

- Sift down swaps node with larger child to restore heap property.

- ChangePriority calls sift up or sift down depending on priority
  change.

- Remove element by changing priority to infinity, sift up, then extract
  max.

> KEY TERMS:

- Max heap - binary tree where parent \>= children. Example: root is
  max.

- GetMax - returns max value at root in O(1).

- SiftUp - move new element up by swapping with parent if larger.

- SiftDown - move element down by swapping with larger child.

- ChangePriority - update element priority, then sift up or down.

- ExtractMax - remove root by replacing with leaf and sifting down.

> QUESTIONS:
>
> 1\. What is the max heap property? Ans: Parent node value is greater
> or equal to child nodes. 2. Where is the maximum value stored in a max
> heap? Ans: At the root node.
>
> 3\. How does the insert operation maintain the heap property? Ans: By
> attaching new element at leaf and sifting up.
>
> 4\. What does the extract max operation do first? Ans: Replaces root
> with a leaf, then sifts down.
>
> 5\. How can an element be removed from a max heap? Ans: Change its
> priority to infinity, sift up, then extract max.
>
> **6.** **Binary Max Heap Pseudocode**

- Heap stored in array H, with maxSize as max nodes, size as current
  nodes.

- Example: heap size 9 in array of size 13; values beyond size 9
  ignored.

- Tree stored implicitly; parent and children indices computed by
  formulas.

- SiftUp moves element up while greater than parent.

- SiftDown moves element down by swapping with largest child if smaller.

- Insert adds element at end, then SiftUp.

- ExtractMax removes root, replaces with last leaf, then SiftDown.

- Remove sets element priority to infinity, SiftUp, then ExtractMax.

- ChangePriority updates value, then SiftUp or SiftDown based on new
  priority.

> KEY TERMS:

- Heap - a tree stored in an array with parent-child relations by index.

- SiftUp - move element up to restore heap property.

- SiftDown - move element down to restore heap property.

- ExtractMax - remove and return max element (root).

- Insert - add new element and restore heap.

- Remove - delete element by raising priority then extracting max.

- ChangePriority - update element priority and restore heap.

> QUESTIONS: 1. What does SiftUp do? Ans: Moves an element up while it
> is greater than its parent to restore heap property.
>
> 2\. How do you find the left child index of node i? Ans: Multiply i by
> 2.
>
> 3\. What happens during ExtractMax? Ans: Root value is saved, replaced
> by last leaf, size decreased, then SiftDown called.
>
> 4\. How is an element removed from the heap? Ans: Set its priority to
> infinity, SiftUp to root, then ExtractMax.
>
> 5\. When do you call SiftDown after ChangePriority? Ans: When the new
> priority is smaller than the old priority.

**7.** **Heap Sort Algorithm Using Binary Heaps**

- Heap sort uses binary heaps to sort arrays efficiently.

- Insert all elements into a priority queue (binary heap).

- Extract maximum elements one by one and place them at the end of the
  array.

- This method runs in O(n log n) time, which is optimal for
  comparison-based sorting.

- Heap sort is a generalization of selection sort but uses a binary heap
  to find max quickly.

- Building a heap from an array is done by calling SiftDown from the
  middle of the array to the start.

- Heap sort can be done in-place by first building a heap in the array,
  then repeatedly swapping the max with the last element and reducing
  heap size.

- Heap sort has worst-case O(n log n) time, unlike quicksort which has
  average O(n log n) but worse worst-case.

KEY TERMS:

- Binary Heap - a complete binary tree where each parent node is greater
  than or equal to its children.

- Priority Queue - a data structure that allows quick access to the
  maximum element.

- SiftDown - operation to restore heap property by moving an element
  down the tree.

- BuildHeap - process of turning an array into a binary heap by calling
  SiftDown on nodes from n/2 down to 1.

- In-place Algorithm - an algorithm that sorts the array without using
  extra memory.

QUESTIONS:

1\. What is the time complexity of heap sort? Ans: O(n log n)

2.  How does BuildHeap work? Ans: Calls SiftDown from middle of array
    down to root to fix heap property.

3.  What is the advantage of heap sort over selection sort? Ans: Heap
    sort uses a binary heap to find max in O(log n) instead of scanning
    entire array.

4.  Is heap sort an in-place algorithm? Ans: Yes, it sorts the array
    without extra memory.

5.  Why combine quicksort and heap sort in Introsort? Ans: To get
    average fast quicksort and worst-case O(n log n) guarantee from heap
    sort.

**8.** **Naive Implementations of Disjoint Sets**

- Disjoint sets store groups of integers from 1 to n.

- Each set has a unique ID, chosen as the smallest element in the set.

- Use an array called smallest to store the ID for each element.

- MakeSet(i) sets smallest\[i\] = i, Find(i) returns smallest\[i\], both
  O(1) time.

- Union(i, j) merges sets by updating smallest array for all elements,
  O(n) time.

- Linked lists can represent sets with the tail as the ID.

- Union with linked lists is O(1) by appending lists, but Find can be
  O(n).

- Using trees instead of lists can improve efficiency.

KEY TERMS:

- Disjoint sets - sets with no common elements. Example: {2,3}, {5},
  {1,4}

- ID of set - smallest element in the set. Example: set {2,3} has ID 2

- smallest array - stores ID for each element. Example: smallest\[3\] =
  2 means element 3 is in set with ID 2

- MakeSet - create a set with one element. Example: MakeSet(5) means
  smallest\[5\] = 5

- Find - find ID of set containing element. Example: Find(3) returns
  smallest\[3\]

- Union - merge two sets. Example: Union(2,5) merges sets containing 2
  and 5

QUESTIONS:

1.  What is the ID of a set in the naive implementation?  
    Ans: The smallest element in the set.

2.  What is the time complexity of MakeSet and Find operations?  
    Ans: Both are constant time, O(1).

3.  Why is the Union operation slow in the naive implementation?  
    Ans: Because it updates the smallest array for all n elements,
    taking O(n) time.

4.  How does representing sets as linked lists improve Union?  
    Ans: Union can be done in constant time by appending lists.

5.  What is the downside of using linked lists for Find?  
    Ans: Find can take linear time because it may need to traverse the
    whole list.

**9.** **Naive Implementations of Disjoint Sets**

- Disjoint sets can be represented as linked lists.

- The tail of the list is the ID of the set.

- To find the set ID of an element, follow next pointers to the tail.

- Merging two sets by appending one list to another is constant time.

- Long lists make find operations slower over time.

- Another way is to merge sets as trees, not lists.

- Each set is a rooted tree; the root is the set ID.

- Parent array stores the parent of each element; root points to itself.

- Find operation follows parent links to the root.

- Union merges two trees by attaching the smaller height tree under the
  larger height tree root.

- Keeping trees shallow improves find operation speed.

KEY TERMS:

- Disjoint set - a collection of sets with no overlap.

- Root - the top element of a tree, points to itself.

- Parent array - stores parent of each element; parent\[i\] = j means j
  is parent of i.

- Find operation - finds the root of the tree containing an element.

- Union operation - merges two sets by linking roots.

- Tree height - length of the longest path from root to leaf.

QUESTIONS:

1.  What is the ID of a set in the linked list representation? Ans: The
    tail element of the list.

2.  How do you find the root of a tree in the disjoint set? Ans: Follow
    parent pointers until the element points to itself.

3.  Why do we attach the smaller height tree under the larger height
    tree? Ans: To keep the trees shallow and speed up find operations.

4.  What does MakeSet(i) do? Ans: Creates a new set with element i as
    its own root.

5.  What is the worst-case running time of the find operation? Ans: At
    most the height of the tree containing the element.

**Module 4 \[Hash Table\]**

**1. Hashing Applications**

- Hashing is a powerful technique used in many fast algorithms.

- Blockchain is a recent application of hashing, related to
  cryptocurrencies like Bitcoin.

- Programming languages use hashing in data structures like Python's
  dict and Java's hash map.

- Hashing helps programming language implementations quickly identify
  keywords like for, if, while.

- File systems use hashing to map human-readable paths to physical file
  locations on disk.

- Digital signatures use hashing to secure electronic documents,
  ensuring authenticity and preventing forgery.

- Digital signatures solve three problems: hard to copy signature, proof
  of authorship, and hard to change document content.

KEY TERMS:

- Hashing - technique to quickly find or store data. Example: dict in
  Python.

- Blockchain - a system using hashing for secure transactions. Example:
  Bitcoin.

- Digital signature - a secure electronic signature using hashing.
  Example: electronic check.

- Keyword recognition - using hashing to identify programming language
  keywords. Example: for, if.

- File system mapping - hashing to link file paths to disk locations.

QUESTIONS:

1\. What is hashing used for in programming languages? Ans: To quickly
find data in structures like dict or hash map.

2\. How does hashing help in digital signatures? Ans: It makes
signatures secure and documents hard to forge.

3\. What is blockchain based on? Ans: Hashing for secure and verifiable
transactions.

4\. Why do compilers use hashing? Ans: To quickly recognize keywords in
code.

5\. How do file systems use hashing? Ans: To map file paths to physical
disk locations.

**2.** **What are Hash Functions**

- Hash functions map objects to integers from 0 to m-1, where m \> 0.

- Example: encoding international phone numbers as small integers from 0
  to 999.

- Cardinality m is the number of different hash values.

- Hash functions should be fast to compute.

- Ideally, different objects have different hash values.

- If more objects than m, collisions happen (two objects get same hash).

- We want small collision probability, not zero collisions.

- Direct addressing with size m is not possible if collisions exist.

KEY TERMS:

- Hash function - maps objects to integers in range 0 to m-1. Example:
  phone numbers to small integers.

- Cardinality - number of possible hash values (m).

- Collision - when two different objects have the same hash value.
  Example: two phone numbers hashing to same code.

- Direct addressing - using hash value as index in an array.

QUESTIONS:

1\. What is a hash function? Ans: A function that maps objects to
integers from 0 to m-1.

2\. Why can't we have zero collisions if number of objects \> m? Ans:
Because of the pigeonhole principle.

3\. What is a collision in hashing? Ans: When two different objects have
the same hash value.

4\. Why do we want hash functions to be fast? Ans: To quickly compute
hash values for objects.

5\. Can we use direct addressing if collisions happen? Ans: No, direct
addressing requires unique hash values.

**3.** **Chaining to Handle Collisions in Hash Tables**

- A map stores pairs of keys and values, like phone numbers to names.

- Hash function maps keys (phone numbers) to array indexes.

- Collisions happen when two keys map to the same index.

- Chaining solves collisions by storing multiple pairs in a list at each
  array cell.

- Each array cell holds a doubly linked list of pairs (name, phone
  number).

- To add a contact, compute hash, go to array cell, append to list.

- To find or change a contact, compute hash, search list in that cell.

- To remove a contact, compute hash, find and delete from list.

KEY TERMS:

- Map - data structure storing key-value pairs. Example: phone number to
  name.

- Hash function - converts key to an integer index. Example: phone
  number to 0-7.

- Collision - when two keys have the same hash value. Example: two phone
  numbers both hash to 4.

- Chaining - method to handle collisions by storing multiple items in a
  list at one array index.

- Doubly linked list - list where each element links to next and
  previous elements.

QUESTIONS:

> 1\. What is a collision in a hash table?  
> Ans: When two keys map to the same array index.

2.  How does chaining solve collisions?  
    Ans: By storing multiple key-value pairs in a linked list at the
    same array cell.

3.  What data structure is used in each array cell for chaining?  
    Ans: A doubly linked list of pairs (key, value).

4.  How do you update a value for an existing key in chaining?  
    Ans: Find the key in the list at the hash index and change its
    value.

5.  What are the main operations of a map?  
    Ans: HasKey (check key), Get (retrieve value), Set (add or update
    value).

**4.** **Hash Tables and Sets Implementation**

- Set is a data structure with methods to add, remove, and find objects.

- Examples of sets: students on campus, phone numbers in phone book,
  keywords in programming language.

- Set can be implemented using chaining like maps.

- One way: map objects to a single value true, but this wastes space.

- Better way: store only objects in chains, no pairs.

- To find an object: compute hash, go to chain, check if object is
  there.

- To add an object: check if already in chain; if not, append it.

- To remove an object: check if in chain; if yes, erase it.

- Hash table is an implementation of set or map using hashing.

- Examples: unordered_set in C++, HashSet in Java, set in Python.

- Memory use is Theta(n + m), operations take Theta(c + 1) time.

- Goal: keep m and c small for efficiency.

KEY TERMS:

- Set - data structure with add, remove, find methods. Example: phone
  numbers.

- Hash table - implementation of set or map using hashing. Example:
  unordered_map in C++.

- Chaining - technique using linked lists to handle collisions in hash
  tables.

- Hash function - computes index for object in hash table.

- Chain - linked list at each index in hash table storing objects.

QUESTIONS:

1.  What is a set in data structures? Ans: A set stores objects with
    add, remove, and find methods.

2.  How does chaining help in hash tables? Ans: It stores objects in
    linked lists to handle collisions.

3.  Why is storing pairs (object, true) in a map inefficient for sets?
    Ans: It wastes space by storing unnecessary values.

4.  What is the time complexity of operations in chaining? Ans:
    Theta(c + 1), where c is longest chain length.

5.  Name examples of hash table implementations in programming
    languages. Ans: unordered_set in C++, HashSet in Java, set in
    Python.

**5. Hashing Phone Numbers**

- Phone numbers are converted to integers from 0 to 10^(L)-1, where L is
  max length (usually 15).

- Choose a prime number P bigger than 10^(L).

- Choose hash table size M (cardinality of hash function).

- Pick random parameters A (1 to P-1) and B (0 to P-1).

- Hash function formula: h(x) = ((A\*x + B) mod P) mod M.

- This hash function is fast and easy to compute.

- Use chaining to store phone number and name pairs in hash table.

- This method solves mapping phone numbers to names efficiently.

KEY TERMS:

- Prime number P - a number bigger than max phone number, used in
  modulo. Example: P \> 10^15.

- Cardinality M - size of hash table and range of hash function.
  Example: M = 1000.

- Parameters A, B - random integers used in hash function. Example: A
  between 1 and P-1, B between 0 and P-1.

- Chaining - method to handle collisions by storing multiple items in
  linked lists.

QUESTIONS:

1\. Why choose a prime number P bigger than max phone number? Ans: To
ensure all phone numbers are less than P for modulo operation.

2\. What is the role of parameters A and B in the hash function? Ans:
They randomize the hash function to reduce collisions.

3\. How does chaining help in hash tables? Ans: It stores multiple items
in the same bucket to handle collisions.

4\. What does cardinality M represent? Ans: The size of the hash table
and range of hash values.

5\. How is the hash value computed? Ans: By ((A\*x + B) mod P) mod M
using chosen parameters.

**6.** **Hashing Names**

- We want to map names to phone numbers using hashing.

- Strings have no obvious integer form like phone numbers.

- Use all characters in the string to avoid many collisions.

- Characters are converted to integers using ASCII or Unicode.

- Choose a large prime number B for modulo operations.

- Use polynomial family of hash functions with parameter x.

- Hash value is sum of characters times powers of x modulo B.

- Java's String hashCode uses x = 31 and no modulo for speed.

KEY TERMS:

- Hash function - converts strings to numbers for indexing. Example:
  polynomial hash.

- ASCII/Unicode - encoding to convert characters to integers.

- Prime number B - large prime used for modulo to keep hash values
  small.

- Polynomial family - hash functions using polynomial formula with
  parameter x.

QUESTIONS:

1\. Why use all characters in string hashing? Ans: To reduce collisions
by differentiating strings. 2. What encoding converts characters to
integers? Ans: ASCII or Unicode.

3\. What is the role of prime number B? Ans: Keeps hash values within a
fixed range.

4\. How does polynomial hash work? Ans: Sum of character codes times
powers of x modulo B. 5. What value of x does Java use in String
hashCode? Ans: 31

**7. How Blockchain Works - Julia's Diary and Bank**

- Blockchain is like a diary that records all transactions.

- Showing the whole diary to prove a transaction is inefficient and
  insecure.

- Instead, show only hashes of records to prove transactions.

- Each record's hash includes the hash of the previous record.

- This chaining of hashes makes forgery very hard.

- Transactions are grouped into blocks, like pages in a diary.

- Blocks form a chain, called Blockchain.

- Adding blocks requires computing power and difficulty adjusts to keep
  block time steady (e.g., one block every 10 minutes in Bitcoin).

KEY TERMS:

- Blockchain - a chain of blocks recording transactions securely.

- Hash - a unique code representing data, used to verify records.
  Example: hash of "Had breakfast" is 364.

- Block - a group of transactions bundled together.

- Diary - metaphor for the distributed ledger of transactions.

- Forgery - faking or changing records, which is very hard in
  Blockchain.

- Nonce - a special number added to records to meet hash conditions.

QUESTIONS:

1\. Why is showing the whole diary inefficient? Ans: It reveals other
people's transactions and is too large to check.

2\. How does chaining hashes prevent forgery? Ans: Changing one record
requires changing all following hashes, which is very hard.

3\. What is the role of nonce in Blockchain? Ans: It helps create a hash
that meets difficulty rules.

4\. Why group transactions into blocks? Ans: To make verification easier
and more efficient.

5\. How does the system control how fast blocks are added?

**MODULE 5 \[Binary Search Tree\]**

**1.Search Trees**

- Binary search trees help solve local search problems like finding
  words in a dictionary or emails in a date range.

- Each element has a key from a linearly ordered set (like numbers,
  dates, or heights).

- Operations needed: range search (find elements between x and y),
  nearest neighbors (find closest elements to z), insert, and delete.

- Hash tables are fast for insert and delete but bad for range search
  and nearest neighbors.

- Arrays allow binary search but are slow for insert and delete.

- Binary search trees combine the benefits: fast search like arrays and
  easier insert/delete.

- A binary search tree has nodes with keys, values, and pointers to
  parent, left child, and right child.

- Left subtree keys are smaller than the node's key; right subtree keys
  are larger.

- Example trees: Tree B satisfies the search tree property; Tree A and C
  have errors in left/right subtree keys.

KEY TERMS:

- Local search problem - searching elements with keys in a range or
  closest to a value. Example: find emails between two dates.

- Binary search tree - a tree where left children have smaller keys and
  right children have larger keys than the node.

- Range search - find all elements with keys between two values.

- Nearest neighbors - find elements closest to a given key.

- Insert - add a new element with a key.

- Delete - remove an element with a key.

QUESTIONS:

1.  What property must a binary search tree satisfy?  
    Ans: Left subtree keys are smaller, right subtree keys are larger
    than the node's key.

2.  Why are hash tables not good for range search?  
    Ans: They only check if an element exists, not find elements in a
    range.

3.  What operations should a data structure for local search support?  
    Ans: Range search, nearest neighbors, insert, and delete.

4.  Which example tree satisfies the binary search tree property?  
    Ans: Tree B.

5.  What happens if a smaller key is in the right subtree?  
    Ans: It violates the binary search tree property.

**9.** **Merge and Split Operations**

- Merge combines two binary search trees into one, but only if all keys
  in the first tree are smaller than all keys in the second.

- MergeWithRoot is a simple merge using an extra node as root, placing
  one tree as left child and the other as right child.

- Without an extra node, find the largest element in the left tree,
  remove it, and use it as the root to merge.

- Merge operation can unbalance AVL trees if one tree is much bigger
  than the other.

- AVLTreeMergeWithRoot fixes balance by merging subtrees of similar
  height, climbing down the bigger tree's edge.

- Split breaks one tree into two trees based on a key x: one with
  elements less than x, the other with elements greater than x.

- Split works by searching for x, then merging smaller and bigger
  subtrees separately.

- Both merge and split operations run in O(log n) time on AVL trees.

KEY TERMS:

- Merge - combining two BSTs where all keys in one are smaller than the
  other.

- MergeWithRoot - merging two trees with an extra node as root.

- AVLTreeMergeWithRoot - balanced merge that maintains AVL tree
  properties.

- Split - dividing one BST into two based on a key.

- Height - the length of the longest path from root to leaf in a tree.

DEMO STEPS:

1\. MergeWithRoot:

- Given node T, set R1 as left child, R2 as right child.

- Adjust heights and return T.

- Merge without extra node:

  - Find largest element T in R1.

  - Remove T from R1.

  - Use MergeWithRoot with T as root, R1 as left, R2 as right.

- AVLTreeMergeWithRoot:

  - If heights differ by at most 1, merge with root.

  - If R1 taller, merge R1's right child with R2, rebalance at R1.

  - If R2 taller, merge R1 with R2's left child, rebalance at R2.

- Split:

  - Search for key x.

  - If x \< root key, split left subtree, merge right subtree with right
    child.

  - If x \> root key, split right subtree, merge left subtree with left
    child.

  - Return two trees: less than x and greater than x.
