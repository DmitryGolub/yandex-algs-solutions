from __future__ import annotations
import unittest


class StackFullError(Exception): ...
class StackEmptyError(Exception): ...
class QueueFullError(Exception): ...
class QueueEmptyError(Exception): ...


class ArrayStack:
    """Стек фиксированного размера на массиве."""
    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._a = [None] * capacity
        self._top = -1

    @property
    def capacity(self) -> int:
        return len(self._a)

    def is_empty(self) -> bool:
        return self._top == -1

    def is_full(self) -> bool:
        return self._top == self.capacity - 1

    def push(self, x):
        if self.is_full():
            raise StackFullError("stack is full")
        self._top += 1
        self._a[self._top] = x

    def pop(self):
        if self.is_empty():
            raise StackEmptyError("stack is empty")
        x = self._a[self._top]
        self._a[self._top] = None
        self._top -= 1
        return x

    def peek(self):
        if self.is_empty():
            raise StackEmptyError("stack is empty")
        return self._a[self._top]

    def __len__(self):
        return self._top + 1

    def __repr__(self):
        return f"ArrayStack({self._a[:self._top+1]!r})"


class ArrayQueue:
    """Кольцевая очередь фиксированного размера на массиве."""
    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._a = [None] * capacity
        self._head = 0  # индекс фронта
        self._tail = 0  # индекс позиции для следующей вставки
        self._size = 0

    @property
    def capacity(self) -> int:
        return len(self._a)

    def is_empty(self) -> bool:
        return self._size == 0

    def is_full(self) -> bool:
        return self._size == self.capacity

    def enqueue(self, x):
        if self.is_full():
            raise QueueFullError("queue is full")
        self._a[self._tail] = x
        self._tail = (self._tail + 1) % self.capacity
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise QueueEmptyError("queue is empty")
        x = self._a[self._head]
        self._a[self._head] = None
        self._head = (self._head + 1) % self.capacity
        self._size -= 1
        return x

    def front(self):
        if self.is_empty():
            raise QueueEmptyError("queue is empty")
        return self._a[self._head]

    def __len__(self):
        return self._size

    def __repr__(self):
        return f"ArrayQueue(size={self._size}, head={self._head}, tail={self._tail})"


# ---------------------- ТЕСТЫ ----------------------

class TestArrayStack(unittest.TestCase):
    def test_push_pop_peek(self):
        s = ArrayStack(3)
        self.assertTrue(s.is_empty())
        s.push(10); s.push(20)
        self.assertEqual(len(s), 2)
        self.assertEqual(s.peek(), 20)
        self.assertEqual(s.pop(), 20)
        self.assertEqual(s.pop(), 10)
        self.assertTrue(s.is_empty())

    def test_overflow_underflow(self):
        s = ArrayStack(1)
        s.push(1)
        self.assertTrue(s.is_full())
        with self.assertRaises(StackFullError):
            s.push(2)
        s.pop()
        with self.assertRaises(StackEmptyError):
            s.pop()

class TestArrayQueue(unittest.TestCase):
    def test_fifo_and_wrap(self):
        q = ArrayQueue(3)
        q.enqueue(1); q.enqueue(2); q.enqueue(3)
        self.assertTrue(q.is_full())
        self.assertEqual(q.front(), 1)
        self.assertEqual(q.dequeue(), 1)  # освободили место в начале
        q.enqueue(4)  # проверяем кольцевой переход
        self.assertEqual([q.dequeue(), q.dequeue(), q.dequeue()], [2, 3, 4])
        self.assertTrue(q.is_empty())

    def test_overflow_underflow(self):
        q = ArrayQueue(2)
        q.enqueue("a"); q.enqueue("b")
        with self.assertRaises(QueueFullError):
            q.enqueue("c")
        q.dequeue(); q.dequeue()
        with self.assertRaises(QueueEmptyError):
            q.dequeue()

if __name__ == "__main__":
    unittest.main()