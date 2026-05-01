#problem 36. Valid Sudoku 
from collections import defaultdict
from typing import List


class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        checker = defaultdict(list)

        for y in range (len(board)):
            for x in range(len(board)):
                if board[x][y] != ".":
                    if board[x][y] in checker[("COL" + str(x+1))] or board[x][y] in checker[("ROW" + str(y+1))] or board[x][y] in checker[("GRO" + str((x//3)+1) + "." + str((y//3)+1))]:
                        return False
                    else:
                        checker[("COL" + str(x+1))].append(board[x][y])
                        #print(("COL" + str(x+1)))
                        #print(board[x][y])
                        checker[("ROW" + str(y+1))].append(board[x][y])
                        #print(("ROW" + str(y+1)))
                        #print(board[x][y])
                        checker[("GRO" + str((x//3)+1) + "." + str((y//3)+1))].append(board[x][y])
                        #print(("GRO" + str((x//3)+1) + "." + str((y//3)+1)))
                        #print(board[x][y])
                    
        return True

sol = Solution()
board1 = [["5","3",".",".","7",".",".",".","."]
,["6",".",".","1","9","5",".",".","."]
,[".","9","8",".",".",".",".","6","."]
,["8",".",".",".","6",".",".",".","3"]
,["4",".",".","8",".","3",".",".","1"]
,["7",".",".",".","2",".",".",".","6"]
,[".","6",".",".",".",".","2","8","."]
,[".",".",".","4","1","9",".",".","5"]
,[".",".",".",".","8",".",".","7","9"]]

board2 = [["8","3",".",".","7",".",".",".","."]
,["6",".",".","1","9","5",".",".","."]
,[".","9","8",".",".",".",".","6","."]
,["8",".",".",".","6",".",".",".","3"]
,["4",".",".","8",".","3",".",".","1"]
,["7",".",".",".","2",".",".",".","6"]
,[".","6",".",".",".",".","2","8","."]
,[".",".",".","4","1","9",".",".","5"]
,[".",".",".",".","8",".",".","7","9"]]

print(sol.isValidSudoku(board1),sol.isValidSudoku(board2))
