class Queue:
    def __init__(self, capacity):
        self.__capacity = capacity
        self.__array = [None] * capacity
        self.__myFront = -1
        self.__myBack = -1
        self.__size = 0

    def size(self):
        return self.__size

    def isEmpty(self):
        return self.__size == 0

    def front(self):
        if self.__size > 0:
            return self.__array[self.__myFront]
        return None

    def back(self):
        if self.__size > 0:
            return self.__array[self.__myBack]
        return None

    def enqueue(self, item):
        if self.__size < self.__capacity:
            if self.__size == 0:
                self.__myFront = 0
            self.__myBack  = (self.__myBack + 1) % self.__capacity
            self.__array[self.__myBack] = item
            self.__size += 1

    def dequeue(self):
        if self.__size > 0:
            if self.__size == 1:
                self.__myBack = -1
            self.__myFront = (self.__myFront + 1) % self.__capacity
            self.__size -= 1
            return self.__array[self.__myFront]
        return None

    def show(self):
        i = self.__myFront
        while i != self.__myBack:
            print(self.__array[i])
            i = (i + 1) % self.__capacity
        print(self.__array[i])

q = Queue(5)
for i in range(5):
    q.enqueue(i)
    print(f"front: {q.front()}, back: {q.back()}")
print("=====================")
for i in range(5):
    q.dequeue()
    print(f"front: {q.front()}, back: {q.back()}")
# q.show()