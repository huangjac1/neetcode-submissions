class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top,bottom = 0, len(matrix)-1

        while top <= bottom:
            middle = (top+bottom)//2

            if target > matrix[middle][-1]:
                top = middle+1
            elif target < matrix[middle][0]:
                bottom = middle-1

            else:
                break

        if not (top <= bottom):
            return False
        row = (top+bottom)//2
        l,r = 0, len(matrix[0])
        while l <= r:
            middle = (l+r)//2
            if matrix[row][middle] == target:
                return True
            if matrix[row][middle] < target:
                l = middle+1
            else:
                r = middle-1
        return False
