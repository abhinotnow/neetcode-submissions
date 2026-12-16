class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        visited = set()
        count = 0

        def bfs(r,c):
            search = deque()
            search.append((r,c))
            visited.add((r,c))

            while search:
                dirs= [[1,0], [-1,0], [0,1], [0,-1]]
                row, col = search.popleft()
                for dr, dc in dirs:
                    r = row + dr
                    c = col + dc
                    if r in range(rows) and c in range(cols) and grid[r][c] == "1" and (r,c) not in visited:
                        search.append((r,c))
                        visited.add((r,c))
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r,c) not in visited:
                    bfs(r,c)
                    count += 1
        return count

