class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        visited = set()  # Stores (row, col) for each land cell we've explored.

        # Each pair tells us how to change (row, col) to check one side.
        # In order: right, left, down, up.
        directions = ((0, 1), (0, -1), (1, 0), (-1, 0))

        def dfs(i, j):
            # If we stepped outside the grid or reached water, the side we
            # just crossed is an exposed edge of the land cell we came from.
            # Count that one edge and stop exploring in this direction.
            if i >= rows or j >= cols or i < 0 or j < 0 or grid[i][j] == 0:
                return 1

            # If we've already visited this land cell, the side we crossed
            # connects two land cells. It's an internal edge, so it adds 0.
            if (i, j) in visited:
                return 0

            # We're on new land. Mark it before checking its neighbours so
            # that a neighbour can't send us back here to process it again.
            visited.add((i, j))

            # Each DFS call keeps its own subtotal of exposed edges.
            perim = 0
            for direction in directions:
                # Call dfs on the neighbour across this side. If it's water
                # or out of bounds, we get 1 back immediately. If it's new
                # land, DFS explores from there and returns its subtotal.
                perim += dfs(i + direction[0], j + direction[1])

            # Pass the subtotal back to the call that brought us here.
            return perim

        # Scan the grid until we find land, which gives DFS a starting point.
        for i in range(rows):
            for j in range(cols):
                if grid[i][j]:
                    # The problem guarantees one connected island, so DFS
                    # from this first land cell reaches the entire island.
                    return dfs(i, j)