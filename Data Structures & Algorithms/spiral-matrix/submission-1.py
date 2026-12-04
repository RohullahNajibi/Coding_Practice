class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        left, right = 0, len(matrix[0])
        top, bottom = 0, len(matrix)
        elems = []
        while left < right and top < bottom:
            # left - right
            for i in range(left, right):
                elems.append(matrix[left][i])
            top += 1
            # top - bottom
            for i in range(top, bottom):
                elems.append(matrix[i][right - 1])
            right -= 1

            # right to left
            if top < bottom:
                for i in range(right-1, left - 1, -1):
                    elems.append(matrix[bottom - 1][i]) 
                bottom -= 1
            # bottom to top
            if left < right:
                for i in range(bottom-1, top-1, -1):
                    elems.append(matrix[i][left])
                left += 1
        return elems
            


