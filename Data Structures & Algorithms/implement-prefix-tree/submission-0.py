class Node:
    def __init__(self, value: str):
        # there are is no char type in python - assume str of len[1]
        self.value = value
        self.children = {}
        self.is_end_of_word = False

class PrefixTree:

    def __init__(self):
        self.__head_node = Node("")     

    def insert(self, word: str) -> None:
        curr = self.__head_node
        for char in word:
            if char not in curr.children:
                curr.children[char] = Node(char)
            curr = curr.children[char]
        curr.is_end_of_word = True

    def search(self, word: str) -> bool:
        curr = self.__head_node
        for char in word:
            if char not in curr.children:
                return False
            curr = curr.children[char]
        return curr.is_end_of_word

    def startsWith(self, prefix: str) -> bool:
        curr = self.__head_node
        for char in prefix:
            if char not in curr.children:
                return False
            curr = curr.children[char]
        return True