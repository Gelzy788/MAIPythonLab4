import pytest

from algorithms.queue import EmptyQueueError, Queue


def test_queue() -> None:
    """Checks FIFO behavior and basic queue operations."""
    queue = Queue()

    assert queue.is_empty()
    assert len(queue) == 0
    assert not queue

    queue.enqueue(10)
    queue.enqueue(20)

    assert queue
    assert len(queue) == 2
    assert queue.peek() == 10
    assert len(queue) == 2

    assert queue.dequeue() == 10
    assert queue.dequeue() == 20
    assert queue.is_empty()


def test_empty_queue_errors() -> None:
    """Checks that accessing an empty queue raises EmptyQueueError."""
    queue = Queue()

    with pytest.raises(EmptyQueueError):
        queue.dequeue()

    with pytest.raises(EmptyQueueError):
        queue.peek()


def test_queue_reuse() -> None:
    """Checks that the queue can be reused after becoming empty."""
    queue = Queue()

    queue.enqueue(1)
    assert queue.dequeue() == 1
    assert queue.is_empty()

    queue.enqueue(2)
    queue.enqueue(3)

    assert queue.peek() == 2
    assert queue.dequeue() == 2
    assert queue.dequeue() == 3
    assert queue.is_empty()
    assert len(queue) == 0
    assert not queue
