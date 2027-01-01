from collections import deque


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        discovered = set()
        rows, cols = len(grid), len(grid[0])

        def bfs(start):
            q = deque((start,))
            discovered.add(start)
            while q:
                r, c = q.popleft()
                for r_dir, c_dir in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    r_new, c_new = r + r_dir, c + c_dir
                    if (
                        0 <= r_new < rows
                        and 0 <= c_new < cols
                        and grid[r_new][c_new] == "1"
                        and (r_new, c_new) not in discovered
                    ):
                        q.append((r_new, c_new))
                        discovered.add((r_new, c_new))

        components = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r, c) not in discovered:
                    components += 1
                    bfs((r, c))

        return components
