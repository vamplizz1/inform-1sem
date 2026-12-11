class Node:
    def __init__(self, value, previous=None, next_node=None):
        self.value = value
        self.previous = previous
        self.next = next_node


class DoublyLinkedList:
    def __init__(self, values=()):
        self.head = None
        self.tail = None
        self.length = 0
        for value in values:
            self.insert(self.length, value)

    def __len__(self):
        return self.length

    def _node(self, index):
        if index < 0:
            index += self.length
        if not 0 <= index < self.length:
            raise IndexError('Индекс вне списка')
        if index < self.length // 2:
            node = self.head
            for _ in range(index):
                node = node.next
        else:
            node = self.tail
            for _ in range(self.length - index - 1):
                node = node.previous
        return node

    def __getitem__(self, index):
        return self._node(index).value

    def insert(self, index, value):
        index = max(0, min(index if index >= 0 else self.length + index, self.length))
        if index == self.length:
            node = Node(value, self.tail)
            if self.tail:
                self.tail.next = node
            else:
                self.head = node
            self.tail = node
        else:
            following = self._node(index)
            node = Node(value, following.previous, following)
            if following.previous:
                following.previous.next = node
            else:
                self.head = node
            following.previous = node
        self.length += 1

    def pop(self, index=-1):
        node = self._node(index)
        if node.previous:
            node.previous.next = node.next
        else:
            self.head = node.next
        if node.next:
            node.next.previous = node.previous
        else:
            self.tail = node.previous
        self.length -= 1
        return node.value

    def __iter__(self):
        node = self.head
        while node:
            yield node.value
            node = node.next
