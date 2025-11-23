"""
Assignment 6
Part 2: Elementary Data Structures Implementation

This file implements basic data structures from scratch in Python:

1) Array with insertion, deletion, and access
2) Matrix with element access and update
3) Stack using an array
4) Queue using a circular array
5) Singly linked list with insertion, deletion, and traversal
6) Optional rooted tree structure using linked nodes

Each class includes simple methods and a basic self test at the bottom.
"""

from __future__ import annotations
from typing import Any, List, Optional


# ------------- Array implementation -------------


class MyArray:
    """
    Simple dynamic array that supports insertion, deletion, and access
    similar to a lower level array.
    """

    def __init__(self, capacity: int = 4) -> None:
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        self._data: List[Optional[Any]] = [None] * capacity
        self._size: int = 0

    def _resize(self, new_capacity: int) -> None:
        """
        Resize the underlying storage to a new capacity.
        """
        new_data: List[Optional[Any]] = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self._data = new_data

    def insert(self, index: int, value: Any) -> None:
        """
        Insert value at position index.
        Elements from index to end are shifted right by one.
        """
        if index < 0 or index > self._size:
            raise IndexError("Index out of bounds")
        if self._size == len(self._data):
            self._resize(2 * len(self._data))
        for i in range(self._size, index, -1):
            self._data[i] = self._data[i - 1]
        self._data[index] = value
        self._size += 1

    def delete(self, index: int) -> Any:
        """
        Delete the element at position index and return it.
        Elements after index are shifted left by one.
        """
        if index < 0 or index >= self._size:
            raise IndexError("Index out of bounds")
        value = self._data[index]
        for i in range(index, self._size - 1):
            self._data[i] = self._data[i + 1]
        self._data[self._size - 1] = None
        self._size -= 1
        return value

    def get(self, index: int) -> Any:
        """
        Return the element at position index.
        """
        if index < 0 or index >= self._size:
            raise IndexError("Index out of bounds")
        return self._data[index]

    def set(self, index: int, value: Any) -> None:
        """
        Set the element at position index to value.
        """
        if index < 0 or index >= self._size:
            raise IndexError("Index out of bounds")
        self._data[index] = value

    def __len__(self) -> int:
        return self._size

    def __repr__(self) -> str:
        return f"MyArray({self._data[:self._size]!r})"


# ------------- Matrix implementation -------------


class MyMatrix:
    """
    Simple row major matrix with constant time access and update.
    """

    def __init__(self, rows: int, cols: int, initial: Any = 0) -> None:
        if rows <= 0 or cols <= 0:
            raise ValueError("Matrix dimensions must be positive")
        self._rows = rows
        self._cols = cols
        self._data: List[List[Any]] = [
            [initial for _ in range(cols)] for _ in range(rows)
        ]

    def get(self, r: int, c: int) -> Any:
        if r < 0 or r >= self._rows or c < 0 or c >= self._cols:
            raise IndexError("Matrix index out of bounds")
        return self._data[r][c]

    def set(self, r: int, c: int, value: Any) -> None:
        if r < 0 or r >= self._rows or c < 0 or c >= self._cols:
            raise IndexError("Matrix index out of bounds")
        self._data[r][c] = value

    @property
    def shape(self) -> tuple[int, int]:
        return self._rows, self._cols

    def __repr__(self) -> str:
        return "MyMatrix(" + ", ".join(str(row) for row in self._data) + ")"


# ------------- Stack using array -------------


class ArrayStack:
    """
    Stack implementation with an underlying dynamic array.
    Supports push, pop, and peek in constant amortized time.
    """

    def __init__(self, capacity: int = 4) -> None:
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        self._data: List[Optional[Any]] = [None] * capacity
        self._size: int = 0

    def _resize(self, new_capacity: int) -> None:
        new_data: List[Optional[Any]] = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self._data = new_data

    def push(self, value: Any) -> None:
        if self._size == len(self._data):
            self._resize(2 * len(self._data))
        self._data[self._size] = value
        self._size += 1

    def pop(self) -> Any:
        if self._size == 0:
            raise IndexError("Pop from empty stack")
        self._size -= 1
        value = self._data[self._size]
        self._data[self._size] = None
        return value

    def peek(self) -> Any:
        if self._size == 0:
            raise IndexError("Peek from empty stack")
        return self._data[self._size - 1]

    def is_empty(self) -> bool:
        return self._size == 0

    def __len__(self) -> int:
        return self._size

    def __repr__(self) -> str:
        return "ArrayStack(" + repr(self._data[:self._size]) + ")"


# ------------- Queue using circular array -------------


class ArrayQueue:
    """
    Queue implementation using a circular array.
    Supports enqueue and dequeue in constant amortized time.
    """

    def __init__(self, capacity: int = 4) -> None:
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        self._data: List[Optional[Any]] = [None] * capacity
        self._head: int = 0
        self._tail: int = 0
        self._size: int = 0

    def _resize(self, new_capacity: int) -> None:
        new_data: List[Optional[Any]] = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[(self._head + i) % len(self._data)]
        self._data = new_data
        self._head = 0
        self._tail = self._size

    def enqueue(self, value: Any) -> None:
        if self._size == len(self._data):
            self._resize(2 * len(self._data))
        self._data[self._tail] = value
        self._tail = (self._tail + 1) % len(self._data)
        self._size += 1

    def dequeue(self) -> Any:
        if self._size == 0:
            raise IndexError("Dequeue from empty queue")
        value = self._data[self._head]
        self._data[self._head] = None
        self._head = (self._head + 1) % len(self._data)
        self._size -= 1
        return value

    def front(self) -> Any:
        if self._size == 0:
            raise IndexError("Front from empty queue")
        return self._data[self._head]

    def is_empty(self) -> bool:
        return self._size == 0

    def __len__(self) -> int:
        return self._size

    def __repr__(self) -> str:
        items = [self._data[(self._head + i) % len(self._data)]
                 for i in range(self._size)]
        return "ArrayQueue(" + repr(items) + ")"


# ------------- Singly linked list -------------


class ListNode:
    """
    Node for a singly linked list.
    """

    def __init__(self, value: Any, next_node: Optional["ListNode"] = None) -> None:
        self.value = value
        self.next: Optional["ListNode"] = next_node

    def __repr__(self) -> str:
        return f"ListNode({self.value!r})"


class SinglyLinkedList:
    """
    Singly linked list that supports insertion, deletion, and traversal.
    """

    def __init__(self) -> None:
        self.head: Optional[ListNode] = None

    def insert_front(self, value: Any) -> None:
        """
        Insert a new node containing value at the beginning of the list.
        """
        new_node = ListNode(value, self.head)
        self.head = new_node

    def insert_after(self, node: ListNode, value: Any) -> None:
        """
        Insert a new node containing value after the given node.
        """
        if node is None:
            raise ValueError("Node cannot be None")
        new_node = ListNode(value, node.next)
        node.next = new_node

    def delete_value(self, value: Any) -> bool:
        """
        Delete the first node whose value equals the given value.
        Returns True if a node was deleted, False otherwise.
        """
        prev: Optional[ListNode] = None
        curr: Optional[ListNode] = self.head

        while curr is not None:
            if curr.value == value:
                if prev is None:
                    self.head = curr.next
                else:
                    prev.next = curr.next
                return True
            prev = curr
            curr = curr.next

        return False

    def traverse(self) -> List[Any]:
        """
        Return a list containing all values in order.
        """
        result: List[Any] = []
        curr = self.head
        while curr is not None:
            result.append(curr.value)
            curr = curr.next
        return result

    def __repr__(self) -> str:
        return "SinglyLinkedList(" + " -> ".join(str(v) for v in self.traverse()) + ")"


# ------------- Optional rooted tree -------------


class TreeNode:
    """
    Node in a rooted tree.
    Each node stores a value and a list of children.
    """

    def __init__(self, value: Any) -> None:
        self.value = value
        self.children: List["TreeNode"] = []

    def add_child(self, child: "TreeNode") -> None:
        self.children.append(child)

    def __repr__(self) -> str:
        return f"TreeNode({self.value!r})"


class RootedTree:
    """
    Simple rooted tree structure.
    """

    def __init__(self, root_value: Any) -> None:
        self.root = TreeNode(root_value)

    def pre_order(self) -> List[Any]:
        """
        Return a pre order traversal of the tree.
        """

        result: List[Any] = []

        def dfs(node: TreeNode) -> None:
            result.append(node.value)
            for child in node.children:
                dfs(child)

        dfs(self.root)
        return result

    def __repr__(self) -> str:
        return f"RootedTree(root={self.root!r})"


# ------------- Self test for all structures -------------


def _self_test() -> None:
    print("Self test for Part 2 data structures\n")

    # Test MyArray
    print("Testing MyArray")
    arr = MyArray()
    arr.insert(0, 10)
    arr.insert(1, 20)
    arr.insert(1, 15)
    print("Array after insertions:", arr)
    removed = arr.delete(1)
    print("Deleted:", removed)
    print("Array now:", arr)
    print("Element at index 0:", arr.get(0))
    print()

    # Test MyMatrix
    print("Testing MyMatrix")
    mat = MyMatrix(2, 3, initial=0)
    mat.set(0, 0, 1)
    mat.set(1, 2, 5)
    print("Matrix shape:", mat.shape)
    print("Matrix contents:", mat)
    print("Element at (1, 2):", mat.get(1, 2))
    print()

    # Test ArrayStack
    print("Testing ArrayStack")
    stack = ArrayStack()
    stack.push("a")
    stack.push("b")
    stack.push("c")
    print("Stack after pushes:", stack)
    print("Top element:", stack.peek())
    print("Pop:", stack.pop())
    print("Stack now:", stack)
    print()

    # Test ArrayQueue
    print("Testing ArrayQueue")
    queue = ArrayQueue()
    queue.enqueue(1)
    queue.enqueue(2)
    queue.enqueue(3)
    print("Queue after enqueues:", queue)
    print("Front element:", queue.front())
    print("Dequeue:", queue.dequeue())
    print("Queue now:", queue)
    print()

    # Test SinglyLinkedList
    print("Testing SinglyLinkedList")
    sll = SinglyLinkedList()
    sll.insert_front(3)
    sll.insert_front(2)
    sll.insert_front(1)
    print("List after insert_front:", sll)
    # insert after head
    if sll.head is not None:
        sll.insert_after(sll.head, 1.5)
    print("List after insert_after head:", sll)
    deleted = sll.delete_value(2)
    print("Deleted value 2:", deleted)
    print("List now:", sll)
    print("Traversal result:", sll.traverse())
    print()

    # Test RootedTree
    print("Testing RootedTree")
    tree = RootedTree("root")
    child1 = TreeNode("child1")
    child2 = TreeNode("child2")
    tree.root.add_child(child1)
    tree.root.add_child(child2)
    child1.add_child(TreeNode("grandchild1"))
    print("Pre order traversal:", tree.pre_order())
    print("\nSelf test complete.")


if __name__ == "__main__":
    _self_test()
