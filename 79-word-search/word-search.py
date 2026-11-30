class Solution(object):
    def exist(self, board, word):
        """
        :type board: List[List[str]]
        :type word: str
        :rtype: bool
        """
        ROWS = len(board)
        COLS = len(board[0])
        path = set() # we need to keep track of the positions of our cells that we need

        # we need to start at every cell and check if we can form the word from there
        def dfs(r, c, i):
            if i == len(word): # base case if i is already at the length of our word that means we've found the word
                return True
            if (r < 0 or r >= ROWS or c < 0 or c >= COLS or board[r][c] != word[i] or (r,c) in path):
                return False # return false immediately if out of bounds or the character in cell is not the character we need or the cell is already included
            # now this means the character is the character we need and its not in our path now we need to check recursively down the path as DFS to check if we can form the word
            path.add((r, c)) # now add the cell in our path so track duplicates
            result = (dfs(r + 1, c, i + 1) or dfs(r - 1, c, i + 1) or dfs(r, c + 1, i + 1) or dfs(r, c - 1, i + 1))
            path.remove((r, c)) # clean up the path (why? idk)
            return result

        # check every cell in the grid
        for row in range(ROWS):
            for col in range(COLS):
                if dfs(row, col, 0): # we will build a DFS to check for a path from our current cell we will start at 0
                    return True

        # the word cannot be formed in the grid
        return False
        
        