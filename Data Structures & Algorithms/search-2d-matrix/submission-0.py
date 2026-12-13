class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix:
            return False
        
        def checkRow(matrix):
            for row in matrix:
                if row[0] <= target and row[-1] >= target:
                    return row
            
            return False
        
        row = checkRow(matrix)
        if not row:
            return False
        else:
            low = 0
            high = len(row)-1
            mid = low + (high-low)//2

            while low <= high:
                if row[mid] == target:
                    return True
                elif row[mid] < target:
                    low = mid+1
                else:
                    high = mid-1
                
                mid = low + (high-low)//2
                
            return False