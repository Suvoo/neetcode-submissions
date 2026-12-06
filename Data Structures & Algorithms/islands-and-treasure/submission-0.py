class Solution:
    def islandsAndTreasure(self, rooms: List[List[int]]) -> None:

        # start BFS at gate
        m,n = len(rooms),len(rooms[0])
        q = []
        visited = set()

        for i in range(m):
            for j in range(n):
                if rooms[i][j] == 0:
                    q.append((i,j))
                    visited.add((i,j))
        dist = 0
        directions = [(0,1),(1,0),(0,-1),(-1,0)]
        while q:
            for _ in range(len(q)):
                x,y = q.pop(0)
                rooms[x][y] = dist
                for dx,dy in directions:
                    r = x+dx
                    c = y+dy

                    if r<0 or r>=m or c<0 or c>=n or rooms[r][c] == -1 or (r,c) in visited:
                        continue
                    q.append((r,c))
                    visited.add((r,c))
            dist+=1