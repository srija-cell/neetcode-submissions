class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        R = len(grid)
        C = len(grid[0])
        visited = set()
        max_area = 0


        def dfs(r,c):
            if min(r,c) < 0 or r >= R or c >= C or grid[r][c] == 0 or (r,c) in visited:
                return 0
            visited.add((r,c))
            
            area = 1
            area += dfs(r,c+1)
            area += dfs(r,c-1)
            area += dfs(r+1,c)
            area += dfs(r-1,c)
            return area

        for r in range(R):
            for c in range(C):
                if grid[r][c] == 1 and (r,c) not in visited:
                    current_area = dfs(r,c)
                    max_area = max(max_area, current_area)

        return max_area