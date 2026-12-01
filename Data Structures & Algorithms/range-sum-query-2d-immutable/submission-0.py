class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.__matrix = matrix
        

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        total_sum = 0

        x = row1
        y = col1

        while y <= col2:

            while x <= row2:
                total_sum += self.__matrix[x][y]
                x += 1

            x = row1;
            y += 1
        
        return total_sum

         


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)