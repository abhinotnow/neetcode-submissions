class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        
        def bfs(i,j):
            search_queue = deque()
            visited.add((i,j))
            search_queue.append((i,j))

            dirs = [[1,0], [-1,0], [0,1], [0,-1]]
            while search_queue:
                i,j = search_queue.popleft()
                for x,y in dirs:
                    x = i+x
                    y = j+y
                    if (x in range(rows) and y in range(cols) and grid[x][y]=="1" and (x,y) not in visited):
                        search_queue.append((x,y))
                        visited.add((x,y))
        
        count = 0
        visited = set()
        rows = len(grid)
        cols = len(grid[0])

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "1" and (i,j) not in visited:
                    bfs(i,j)
                    count+=1
        return count