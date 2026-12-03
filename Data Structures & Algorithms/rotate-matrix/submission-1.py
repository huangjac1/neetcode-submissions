class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        rows,cols = len(matrix), len(matrix[0])
        top = 0
        bottom = rows-1
        while top <= bottom:
            for c in range(cols):
                matrix[top][c], matrix[bottom][c] = matrix[bottom][c], matrix[top][c]
            top+=1
            bottom-=1
        for i in range(rows):
            for j in range(i+1,rows):
                matrix[i][j],matrix[j][i] = matrix[j][i],matrix[i][j]

        