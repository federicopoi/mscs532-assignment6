"""
data_structures.py

MSCS-532 Assignment 6, Part 2.

Elementary data structures implemented from scratch:

  DynamicArray       a growable array backed by a raw fixed-size array, resized by
                     doubling (append amortized O(1); insert/remove O(n); access O(1))
  Matrix             a 2-D grid with O(1) get and set
  Stack              LIFO on a dynamic array (push/pop/peek O(1) amortized)
  Queue              FIFO on a circular array (enqueue/dequeue O(1) amortized)
  SinglyLinkedList   head and tail pointers (insert_front/insert_back O(1);
                     search/delete O(n))
  RootedTree         nodes linked to their children (add_child O(1); height/size/
                     preorder O(n))
"""

import ctypes


# ----------------------------------------------------------------------
# Arrays and matrices
# ----------------------------------------------------------------------
class DynamicArray:
    """A growable array built on a low-level fixed-size array."""
    def __init__(self):
        self._n = 0
        self._capacity = 1
        self._A = self._make_array(self._capacity)

    @staticmethod
    def _make_array(capacity):
        return (capacity * ctypes.py_object)()

    def __len__(self):
        return self._n

    def __getitem__(self, i):                      # access, O(1)
        if not 0 <= i < self._n:
            raise IndexError("index out of range")
        return self._A[i]

    def _resize(self, capacity):
        B = self._make_array(capacity)
        for k in range(self._n):
            B[k] = self._A[k]
        self._A = B
        self._capacity = capacity

    def append(self, obj):                         # amortized O(1)
        if self._n == self._capacity:
            self._resize(2 * self._capacity)
        self._A[self._n] = obj
        self._n += 1

    def insert(self, i, obj):                      # O(n): shift elements right
        if not 0 <= i <= self._n:
            raise IndexError("index out of range")
        if self._n == self._capacity:
            self._resize(2 * self._capacity)
        for j in range(self._n, i, -1):
            self._A[j] = self._A[j - 1]
        self._A[i] = obj
        self._n += 1

    def remove(self, i):                           # O(n): shift elements left
        if not 0 <= i < self._n:
            raise IndexError("index out of range")
        value = self._A[i]
        for j in range(i, self._n - 1):
            self._A[j] = self._A[j + 1]
        self._A[self._n - 1] = None
        self._n -= 1
        return value

    def to_list(self):
        return [self._A[i] for i in range(self._n)]


class Matrix:
    """A 2-D grid stored row by row."""
    def __init__(self, rows, cols, fill=0):
        self.rows = rows
        self.cols = cols
        self._data = [[fill] * cols for _ in range(rows)]

    def get(self, r, c):                           # O(1)
        return self._data[r][c]

    def set(self, r, c, value):                    # O(1)
        self._data[r][c] = value

    def __repr__(self):
        return "\n".join(str(row) for row in self._data)


# ----------------------------------------------------------------------
# Stack and queue
# ----------------------------------------------------------------------
class Stack:
    """LIFO stack backed by a dynamic array."""
    def __init__(self):
        self._data = []

    def __len__(self):
        return len(self._data)

    def is_empty(self):
        return len(self._data) == 0

    def push(self, item):                          # amortized O(1)
        self._data.append(item)

    def pop(self):                                 # O(1)
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._data.pop()

    def peek(self):                                # O(1)
        if self.is_empty():
            raise IndexError("peek at empty stack")
        return self._data[-1]


class Queue:
    """FIFO queue backed by a circular array, so both ends are O(1) amortized."""
    DEFAULT_CAPACITY = 8

    def __init__(self):
        self._data = [None] * Queue.DEFAULT_CAPACITY
        self._n = 0
        self._front = 0

    def __len__(self):
        return self._n

    def is_empty(self):
        return self._n == 0

    def first(self):
        if self.is_empty():
            raise IndexError("queue is empty")
        return self._data[self._front]

    def _resize(self, capacity):
        old = self._data
        self._data = [None] * capacity
        walk = self._front
        for k in range(self._n):
            self._data[k] = old[walk]
            walk = (walk + 1) % len(old)
        self._front = 0

    def enqueue(self, item):                       # amortized O(1)
        if self._n == len(self._data):
            self._resize(2 * len(self._data))
        avail = (self._front + self._n) % len(self._data)
        self._data[avail] = item
        self._n += 1

    def dequeue(self):                             # O(1)
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        value = self._data[self._front]
        self._data[self._front] = None
        self._front = (self._front + 1) % len(self._data)
        self._n -= 1
        return value


# ----------------------------------------------------------------------
# Singly linked list
# ----------------------------------------------------------------------
class _Node:
    __slots__ = ("data", "next")

    def __init__(self, data, nxt=None):
        self.data = data
        self.next = nxt


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._n = 0

    def __len__(self):
        return self._n

    def is_empty(self):
        return self._n == 0

    def insert_front(self, data):                  # O(1)
        self.head = _Node(data, self.head)
        if self.tail is None:
            self.tail = self.head
        self._n += 1

    def insert_back(self, data):                   # O(1) thanks to the tail pointer
        node = _Node(data)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._n += 1

    def search(self, value):                       # O(n)
        cur = self.head
        while cur is not None:
            if cur.data == value:
                return True
            cur = cur.next
        return False

    def delete(self, value):                       # O(n): find, then unlink
        prev, cur = None, self.head
        while cur is not None:
            if cur.data == value:
                if prev is None:
                    self.head = cur.next
                else:
                    prev.next = cur.next
                if cur is self.tail:
                    self.tail = prev
                self._n -= 1
                return True
            prev, cur = cur, cur.next
        return False

    def to_list(self):                             # O(n) traversal
        out, cur = [], self.head
        while cur is not None:
            out.append(cur.data)
            cur = cur.next
        return out


# ----------------------------------------------------------------------
# Rooted tree (optional part)
# ----------------------------------------------------------------------
class TreeNode:
    def __init__(self, value):
        self.value = value
        self.children = []                         # links to child nodes

    def add_child(self, node):                     # O(1)
        self.children.append(node)


class RootedTree:
    def __init__(self, root=None):
        self.root = root

    def height(self, node=None):                   # O(n)
        if node is None:
            node = self.root
        if node is None:
            return -1
        if not node.children:
            return 0
        return 1 + max(self.height(child) for child in node.children)

    def size(self, node=None):                     # O(n)
        if node is None:
            node = self.root
        if node is None:
            return 0
        return 1 + sum(self.size(child) for child in node.children)

    def preorder(self, node=None, result=None):    # O(n)
        if result is None:
            result = []
        if node is None:
            node = self.root
        if node is None:
            return result
        result.append(node.value)
        for child in node.children:
            self.preorder(child, result)
        return result


if __name__ == "__main__":
    print("Data structure self-tests")
    print("-" * 40)

    # DynamicArray
    da = DynamicArray()
    for x in [10, 20, 30]:
        da.append(x)
    da.insert(1, 15)          # [10, 15, 20, 30]
    da.remove(0)              # [15, 20, 30]
    print(f"  DynamicArray {da.to_list()}  {'PASS' if da.to_list() == [15, 20, 30] else 'FAIL'}")

    # Matrix
    m = Matrix(2, 3)
    m.set(1, 2, 9)
    print(f"  Matrix get(1,2)={m.get(1, 2)}  {'PASS' if m.get(1, 2) == 9 else 'FAIL'}")

    # Stack
    s = Stack()
    for x in [1, 2, 3]:
        s.push(x)
    ok = s.pop() == 3 and s.peek() == 2 and len(s) == 2
    print(f"  Stack LIFO  {'PASS' if ok else 'FAIL'}")

    # Queue
    q = Queue()
    for x in [1, 2, 3]:
        q.enqueue(x)
    ok = q.dequeue() == 1 and q.first() == 2 and len(q) == 2
    print(f"  Queue FIFO  {'PASS' if ok else 'FAIL'}")

    # SinglyLinkedList
    ll = SinglyLinkedList()
    ll.insert_back(1)
    ll.insert_back(2)
    ll.insert_front(0)        # [0, 1, 2]
    ll.delete(1)              # [0, 2]
    ok = ll.to_list() == [0, 2] and ll.search(2) and not ll.search(1)
    print(f"  SinglyLinkedList {ll.to_list()}  {'PASS' if ok else 'FAIL'}")

    # RootedTree
    root = TreeNode("A")
    b, c = TreeNode("B"), TreeNode("C")
    root.add_child(b)
    root.add_child(c)
    b.add_child(TreeNode("D"))
    tree = RootedTree(root)
    ok = tree.size() == 4 and tree.height() == 2 and tree.preorder() == ["A", "B", "D", "C"]
    print(f"  RootedTree size={tree.size()} height={tree.height()}  {'PASS' if ok else 'FAIL'}")
