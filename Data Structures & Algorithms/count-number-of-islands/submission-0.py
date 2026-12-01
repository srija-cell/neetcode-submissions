class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        island = 0
        R = len(grid)
        C = len(grid[0])

        def dfs(r,c):

            if min(r,c) < 0 or r >= R or c >= C or grid[r][c] == "0" or (r,c) in visited:
                return 0
            visited.add((r,c))
            dfs(r,c+1)
            dfs(r,c-1)
            dfs(r+1,c)
            dfs(r-1,c)
            
        for r in range(R):
            for c in range(C):
                if grid[r][c] == "1" and (r,c) not in visited:
                    island+=1
                    dfs(r,c)
        return island