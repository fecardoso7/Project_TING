from ting_file_management.abstract_queue import AbstractQueue


class Queue(AbstractQueue):
    def __init__(self):
        # Initialize the data structure as a list.
        self.data = list()

    def __len__(self):
        # Return the number of elements in the queue.
        return len(self.data)

    def enqueue(self, value):
        # Add an element to the end of the queue.
        self.data.append(value)

    def dequeue(self):
        # Remove and return the element at the front of the queue.
        return self.data.pop(0)

    def search(self, index):
        # Return the element at the specific position in the queue.
        if 0 > index or index >= len(self.data):
            raise IndexError("Invalid or nonexistent index")
        return self.data[index]
