from ting_file_management.abstract_queue import AbstractQueue


class Queue(AbstractQueue):
    def __init__(self):
        # Initialize the data structure as a list.
        self.__data = list()

    def __len__(self):
        # Return the number of elements in the queue.
        return len(self.__data)

    def enqueue(self, value):
        # Add an element to the end of the queue.
        self.__data.append(value)

    def dequeue(self):
        # Remove and return the element at the front of the queue.
        if len(self.__data) == 0:
            return None
        return self.__data.pop(0)

    def search(self, index):
        # Return the element at the specific position in the queue.
        if 0 <= index < len(self.__data):
            return self.__data[index]
        raise IndexError("Índice Inválido ou Inexistente")
