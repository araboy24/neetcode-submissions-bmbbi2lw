class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rotatedBoard = [list(row) for row in zip(*board[::-1])]
        return self.checkRows(board) and self.checkRows(rotatedBoard) and self.checkBoxes(board)

    def checkRows(self, board: List[List[str]]) -> bool:
        for row in board:
            filteredRow = [num for num in row if num != "."]
            if len(set(filteredRow)) != len(filteredRow):
                return False
        return True

    def checkBoxes(self, board: List[List[str]]) -> bool:
        newBoard = [[] for _ in range(9)]
        for i, row in enumerate(board):
            for j, val in enumerate(row):
                if i < 3 and j < 3:
                    newBoard[0].append(val)
                elif i < 3 and j < 6:
                    newBoard[1].append(val)
                elif i < 3 and j < 9:
                    newBoard[2].append(val)
                elif i < 6 and j < 3:
                    newBoard[3].append(val)
                elif i < 6 and j < 6:
                    newBoard[4].append(val)
                elif i < 6 and j < 9:
                    newBoard[5].append(val)
                elif i < 9 and j < 3:
                    newBoard[6].append(val)
                elif i < 9 and j < 6:
                    newBoard[7].append(val)
                else:
                    newBoard[8].append(val)
        return self.checkRows(newBoard)