from typing import Any


class EmptyQueueError(Exception):
    """Raised when trying to access an element of an empty queue."""


class Queue:
    """Represents a first-in, first-out (FIFO) queue."""

    def __init__(self) -> None:
        self.items = []

    def is_empty(self) -> bool:
        """Returns True if the queue is empty."""
        return len(self.items) == 0

    def enqueue(self, item: Any) -> None:
        """Adds an item to the end of the queue."""
        self.items.append(item)

    def dequeue(self) -> Any:
        """Removes and returns the first element of the queue.

        Raises:
            EmptyQueueError: If the queue is empty.
        """
        if not self.is_empty():
            return self.items.pop(0)
        else:
            raise EmptyQueueError("Dequeue from an empty queue")

    def peek(self) -> Any:
        """Returns the first element of the queue without removing it.

        Raises:
            EmptyQueueError: If the queue is empty.
        """
        if not self.is_empty():
            return self.items[0]
        else:
            raise EmptyQueueError("Peek from an empty queue")

    def __len__(self) -> int:
        return len(self.items)
    
    def __bool__(self) -> bool:
        return not self.is_empty()
