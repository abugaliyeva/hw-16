from typing import List, Any, Dict, Set, Generator
from collections import deque

class StaticArray:
    def __init__(self, capacity: int):
        """
        Initialize a static array of a given capacity.
        """
        self.capacity = capacity
        self.data = [None] * self.capacity

    def set(self, index: int, value: int) -> None:
        """
        Set the value at a particular index.
        """
        if not 0 <= index < self.capacity:
            raise IndexError("Index out of range")
        self.data[index] = value

    def get(self, index: int) -> int:
        """
        Retrieve the value at a particular index.
        """
        if not 0 <= index < self.capacity:
            raise IndexError("Index out of range")
        return self.data[index]
         

class DynamicArray:
    def __init__(self):
        """
        Initialize an empty dynamic array.
        """
        self.data = []

    def append(self, value: int) -> None:
        """
        Add a value to the end of the dynamic array.
        """
        self.data.append(value)

    def insert(self, index: int, value: int) -> None:
        """
        Insert a value at a particular index.
        """
        self.data.insert(index, value)

    def delete(self, index: int) -> None:
        """
        Delete the value at a particular index.
        """
        del self.data[index]

    def get(self, index: int) -> int:
        """
        Retrieve the value at a particular index.
        """
        return self.data[index]
    


class Node:
    def __init__(self, value: int):
        """
        Initialize a node.
        """
        self.value = value
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        """
        Initialize an empty singly linked list.
        """
        self.head = None
        

    def append(self, value: int) -> None:
        """
        Add a node with a value to the end of the linked list.
        """
        newNode = Node(value)
        if self.head is None:
            self.head = newNode
        else: 
            current = self.head
            while current.next is not None:
               current = current.next
            current.next = newNode
   

    def insert(self, position: int, value: int) -> None:
        """
        Insert a node with a value at a particular position.
        """
        newNode = Node(value)
        
        if position == 0:
            newNode.next = self.head
            self.head = newNode
            return
        
        current = self.head
        for i in range(position - 1):
            if current is None:
                raise IndexError("No")
            current = current.next
        if current is None:
             raise IndexError("No")
            
        newNode.next = current.next
        current.next = newNode
            
            
            
        
        

    def delete(self, value: int) -> None:
        """
        Delete the first node with a specific value.
        """
        if self.head is None:
            return 
        
        if self.head.value == value:
            self.head = self.head.next
            return
        
        current = self.head
        while current.next is not None and current.next.value != value:
            current = current.next
        if current.next is not None:
            current.next = current.next.next
        

    def find(self, value: int) -> Node:
        """
        Find a node with a specific value.
        """
       
        current = self.head
        while current is not None :
            if current.value == value:
                return current
            current = current.next
        return None
        

    def size(self) -> int:
        """
        Returns the number of elements in the linked list.
        """
        current = self.head
        count = 0
        while current is not None:
            current = current.next
            count +=1
        return count

    def is_empty(self) -> bool:
        """
        Checks if the linked list is empty.
        """
        if self.head is None:
            return True
        return False

    def print_list(self) -> None:
        """
        Prints all elements in the linked list.
        """
        res = []
        current = self.head
        while current is not None:
            res.append(current.value)
            current = current.next
        print(res)   
    
    def reverse(self) -> None:
        """
        Reverse the linked list in-place.
        """
        prev = None
        current = self.head
        
        while current is not None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev  
             
    
    def get_head(self) -> Node:
        """
        Returns the head node of the linked list.
        """
        return self.head
        
    
    def get_tail(self) -> Node:
        """
        Returns the tail node of the linked list.
        """
        if self.head is None:
            return None
        current = self.head
        while current.next is not None:
         current = current.next
        return current
                   
        

class DoubleNode:
    def __init__(self, value: int, next_node = None, prev_node = None):
        """
        Initialize a double node with value, next, and previous.
        """
        self.value = value
        self.next_node = next_node
        self.prev_node = prev_node

class DoublyLinkedList:
    def __init__(self):
        """
        Initialize an empty doubly linked list.
        """
        self.head = None
        self.tail = None

    def append(self, value: int) -> None:
        """
        Add a node with a value to the end of the linked list.
        """
        newNode = DoubleNode(value)
        if self.tail is None:
            self.head = newNode
            self.tail = newNode
            
        else:
            newNode.prev_node = self.tail
            self.tail.next_node = newNode
            self.tail = newNode
            

    def insert(self, position: int, value: int) -> None:
        newNode = DoubleNode(value)

        if position == 0:
            if self.head is None:
                self.head = newNode
                self.tail = newNode
            else:
                newNode.next_node = self.head
                self.head.prev_node = newNode
                self.head = newNode
            return

        current = self.head
        for _ in range(position - 1):
            if current is None:
                raise IndexError("Index out of range")
            current = current.next_node
        if current is None:
            raise IndexError("Index out of range")

        after = current.next_node
        newNode.prev_node = current
        newNode.next_node = after
        current.next_node = newNode
        if after is None:
            self.tail = newNode
        else:
            after.prev_node = newNode

        
     

    def delete(self, value: int) -> None:
        node = self.find(value)
        if node is None:
            return
        if node.prev_node is None:
            self.head = node.next_node
        else:
            node.prev_node.next_node = node.next_node
        if node.next_node is None:
            self.tail = node.prev_node
        else:
            node.next_node.prev_node = node.prev_node
        

    def find(self, value: int) -> DoubleNode:
        current = self.head
        while current is not None:
            if current.value == value:
                return current
            current = current.next_node
        return None


    def size(self) -> int:
        count = 0
        current = self.head
        while current is not None:
            count += 1
            current = current.next_node
        return count

    def is_empty(self) -> bool:
        """
        Checks if the linked list is empty.
        """
        return self.head is None

    def print_list(self) -> None:
        """
        Prints all elements in the linked list.
        """
        res = []
        current = self.head
        while current is not None:
            res.append(current.value)
            current = current.next_node
        print(res)
    
    def reverse(self) -> None:
        """
        Reverse the linked list in-place.
        """
        current = self.head
        while current is not None:
            current.next_node, current.prev_node = current.prev_node, current.next_node
            current = current.prev_node
        self.head, self.tail = self.tail, self.head
    
    def get_head(self) -> DoubleNode:
        """
        Returns the head node of the linked list.
        """
        return self.head
    
    def get_tail(self) -> DoubleNode:
        """
        Returns the tail node of the linked list.
        """
        return self.tail

class Queue:
    def __init__(self):
        """
        Initialize an empty queue.
        """
        self.data = []

    def enqueue(self, value: int) -> None:
        """
        Add a value to the end of the queue.
        """
        self.data.append(value)

    def dequeue(self) -> int:
        """
        Remove a value from the front of the queue and return it.
        """
        return self.data.pop(0)

    def peek(self) -> int:
        """
        Peek at the value at the front of the queue without removing it.
        """
        return self.data[0]

    def is_empty(self) -> bool:
        """
        Check if the queue is empty.
        """
        return len(self.data) == 0

class TreeNode:
    def __init__(self, value: int):
        """
        Initialize a tree node with value.
        """
        self.value = value
        self.right = None
        self.left = None

class BinarySearchTree:
    def __init__(self):
        """
        Initialize an empty binary search tree.
        """
        self.root = None
        

    def insert(self, value: int) -> None:
        """
        Insert a node with a specific value into the binary search tree.
        """
        newNode = TreeNode(value)
        newNode = TreeNode(value)
        if self.root is None:
            self.root = newNode
            return
        current = self.root
        while True:
            if value < current.value:
                if current.left is None:
                    current.left = newNode
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = newNode
                    return
                current = current.right

    def delete(self, value: int) -> None:
        """
        Remove a node with a specific value from the binary search tree.
        """
        self.root = self._delete(self.root, value)
        
    def _delete(self, node, value):
        if node is None:
            return None
        if value < node.value:
            node.left = self._delete(node.left, value)
        elif value > node.value:
            node.right = self._delete(node.right, value)
        else:
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            successor = node.right
            while successor.left is not None:
                successor = successor.left
            node.value = successor.value
            node.right = self._delete(node.right, successor.value)
        return node

    def search(self, value: int) -> TreeNode:
        """
        Search for a node with a specific value in the binary search tree.
        """
        current = self.root
        while current is not None:
            if value == current.value:
                return current
            if value < current.value:
                current = current.left
            else:
                current = current.right
        return None


    def inorder_traversal(self) -> List[int]:
        """
        Perform an in-order traversal of the binary search tree.
        """
        res = []
        self._inorder(self.root, res)
        return res
    def _inorder(self, node, res):
        if node is None:
            return
        self._inorder(node.left, res)
        res.append(node.value)
        self._inorder(node.right, res)
    
    
    def size(self) -> int:
        """
        Returns the number of nodes in the tree.
        """
        return self._size(self.root)
    def _size(self, node):
        if node is None:
            return 0
        return 1 + self._size(node.left) + self._size(node.right)

    def is_empty(self) -> bool:
        """
        Checks if the tree is empty.
        """
        return self.root is None

    def height(self) -> int:
        """
        Returns the height of the tree.
        """
        return self._height(self.root)

    def _height(self, node):
        if node is None:
            return 0
        return 1 + max(self._height(node.left), self._height(node.right))
    
    def preorder_traversal(self) -> List[int]:
        res = []
        self._preorder(self.root, res)
        return res

    def _preorder(self, node, res):
        if node is None:
            return
        res.append(node.value)
        self._preorder(node.left, res)
        self._preorder(node.right, res)
        
    def postorder_traversal(self) -> List[int]:
        res = []
        self._postorder(self.root, res)
        return res

    def _postorder(self, node, res):
        if node is None:
            return
        self._postorder(node.left, res)
        self._postorder(node.right, res)
        res.append(node.value)

    def level_order_traversal(self) -> List[int]:
        """
        Perform a level order (breadth-first) traversal of the tree.
        """
        res = []
        if self.root is None:
            return res
        queue = deque([self.root])
        while queue:
            node = queue.popleft()
            res.append(node.value)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        return res


    def minimum(self) -> TreeNode:
        """
        Returns the node with the minimum value in the tree.
        """
        if self.root is None:
            return None
        current = self.root
        while current.left is not None:
            current = current.left
        return current

    def maximum(self) -> TreeNode:
        """
        Returns the node with the maximum value in the tree.
        """
        if self.root is None:
            return None
        current = self.root
        while current.right is not None:
            current = current.right
        return current
    
    def is_valid_bst(self) -> bool:
        """
        Check if the tree is a valid binary search tree.
        """
        return self._valid(self.root, float("-inf"), float("inf"))

    def _valid(self, node, low, high):
        if node is None:
            return True
        if not (low < node.value < high):
            return False
        return (self._valid(node.left, low, node.value)
                and self._valid(node.right, node.value, high))
        
def insertion_sort(lst: List[int]) -> List[int]:
    a = lst[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def selection_sort(lst: List[int]) -> List[int]:
    a = lst[:]
    n = len(a)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if a[j] < a[min_index]:
                min_index = j
        a[i], a[min_index] = a[min_index], a[i]
    return a


def bubble_sort(lst: List[int]) -> List[int]:
    a = lst[:]
    n = len(a)
    for i in range(n):
        swapped = False
        for j in range(n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a


def shell_sort(lst: List[int]) -> List[int]:
    a = lst[:]
    n = len(a)
    gap = n // 2
    while gap > 0:
        for i in range(gap, n):
            temp = a[i]
            j = i
            while j >= gap and a[j - gap] > temp:
                a[j] = a[j - gap]
                j -= gap
            a[j] = temp
        gap //= 2
    return a


def merge_sort(lst: List[int]) -> List[int]:
    if len(lst) <= 1:
        return lst[:]
    mid = len(lst) // 2
    left = merge_sort(lst[:mid])
    right = merge_sort(lst[mid:])
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(lst: List[int]) -> List[int]:
    if len(lst) <= 1:
        return lst[:]
    pivot = lst[len(lst) // 2]
    left = [x for x in lst if x < pivot]
    middle = [x for x in lst if x == pivot]
    right = [x for x in lst if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)
