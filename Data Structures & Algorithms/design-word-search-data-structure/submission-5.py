class Node:
     def __init__(self, value=None):
       self.value = value 
       self.children = {}
       self.is_word = False 

class WordDictionary:
    
    def __init__(self):
       self.__head = Node() 

    def addWord(self, word: str) -> None: 
        current = self.__head

        for w in word:
            if w not in current.children:
                current.children[w] = Node(w)

            current = current.children[w] 

        current.is_word = True

    def search(self, word: str) -> bool:
        def dfs(node, index) -> bool:
            if index == len(word):
                return node.is_word

            if word[index] == ".":
                for child in node.children.values():
                    if dfs(child, index + 1):
                        return True
                return False
            else:
                if word[index] in node.children:
                    return dfs(node.children[word[index]], index + 1)
                else: 
                    return False
        
        return dfs(self.__head, 0)