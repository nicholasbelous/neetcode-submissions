class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # if len(matrix) == 0 or len(matrix[0]) == 0:
        #     return False
        y, x = 0, len(matrix[0]) - 1

        while x >= 0 and y < len(matrix):
            cur_num = matrix[y][x]

            if cur_num == target:
                return True
            elif cur_num < target:
                y += 1
            else:
                x -= 1

        return False