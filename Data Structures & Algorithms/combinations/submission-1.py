class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
       list_to_shuffle = range(1, n + 1) # k is the number of [] in output
       output = []
       self.get_combinations(k, 0, [], list_to_shuffle, output)

       return output
    
    def get_combinations(self, k: int, i: int, buffer: List[int], lts: List[int], output: List[List[int]]):
        # 1, 2, 3, 4
        # 1,
        # 1, 2
        # 2,
        print(buffer)

        if len(buffer) == k:
            output.append(list(buffer))
            return
            
        if i == len(lts):
            return
        
        buffer.append(lts[i])
        self.get_combinations(k, i + 1, list(buffer), lts, output)

        # Backtrack
        buffer.pop()
        self.get_combinations(k, i + 1, list(buffer), lts, output)
