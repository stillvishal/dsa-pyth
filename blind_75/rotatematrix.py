class Matrix:
    def __init__(self, r, c):
        self.rows = r
        self.columns = c
        self.matrix = [[0 for _ in range(c)] for _ in range(r)]  

    def inputMatrix(self):
        print("Enter elements row wise : " )
        for i in range(self.rows):
            
            for j in range(self.columns):
                self.matrix[i][j] = int(input(f"Element[{i}][{j}] : "))
             

    def printMatrix(self):

        print("\nMatrix")
        for row in self.matrix:
                print(row)

    def rotate_matrix(self):
        listelem = []
        for i in range(self.rows):
            for j in range(self.columns):
                listelem.append(self.matrix[i][j])
        idx = 0
        for col in range(self.columns - 1, -1, -1):
            for row in range(self.rows):
                self.matrix[row][col] = listelem[idx]
                idx += 1



a = Matrix(2,2)
a.inputMatrix()

a.printMatrix()

a.rotate_matrix()
a.printMatrix()


#leetcode
class Solution(object):
    def rotate(self, matrix):
        rows = len(matrix)
        columns = len(matrix[0])

        listelem = []
        for i in range(rows):
            for j in range(columns):
                listelem.append(matrix[i][j])
        idx = 0
        for col in range(columns - 1, -1, -1):
            for row in range(rows):
                matrix[row][col] = listelem[idx]
                idx += 1