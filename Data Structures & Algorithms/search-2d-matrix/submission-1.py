class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #Start at the top right most column
        row = 0
        col = len(matrix[row]) - 1
        while row < len(matrix) and col >= 0:
            if matrix[row][col] == target:
                return True
            elif target > matrix[row][col]:
                row += 1
            elif target < matrix[row][col]:
                col -= 1
        
        return False



        