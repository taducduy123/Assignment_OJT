class Stack:
    def __init__(self, capacity):
        self.__capacity = capacity
        self.__array = [None] * capacity
        self.__myTop = -1
        self.__size = 0

    def size(self):
        return self.__size

    def isEmpty(self):
        return self.__size == 0

    def top(self):
        if self.__size > 0:
            return self.__array[self.__myTop]
        return None

    def push(self, item):
        if self.__size < self.__capacity:
            self.__myTop += 1
            self.__array[self.__myTop] = item
            self.__size += 1

    def pop(self):
        if self.__size > 0:
            self.__size -= 1
            self.__myTop -= 1
            return self.__array[self.__myTop+1]
        return None