class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        l=[]
        lin=[]
        matrix[:]=matrix[::-1]
        for i in range(len(matrix)):
            for j in range(len(matrix)):
                lin.append(matrix[j][i])
            l.append(lin)
            lin=[]
        matrix[:]=l
        