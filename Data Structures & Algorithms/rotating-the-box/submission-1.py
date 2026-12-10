class Solution:
    def rotateTheBox(self, boxGrid: List[List[str]]) -> List[List[str]]:
        if len(boxGrid) == 0:
            return []
        if len(boxGrid[0]) == 0:
            return [[]]

        rows = len(boxGrid[0])
        matrix = []

        for r in range(rows):
            matrix.append([])

        y = len(boxGrid) - 1

        while y >= 0:
            x = 0
            while x < len(boxGrid[0]):
                matrix[x].append(boxGrid[y][x])
                x += 1
            
            y -= 1

        rows = len(matrix)
        for r in range(rows - 1, -1, -1):
            for c in range(len(matrix[0])):
                if matrix[r][c] == '#':
                    nr = r                                    # where the stone ends up
                    while nr + 1 < rows and matrix[nr + 1][c] == '.':
                        nr += 1                               # fall while the cell below is empty
                    matrix[r][c] = '.'
                    matrix[nr][c] = '#'
                        

        return matrix