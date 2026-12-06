class Solution:
    def countComponents(self, n: int, connections: List[List[int]]) -> int:
        
        # if len(connections) < n-1:
        #     return -1

        def dfs(adj,vis,node):
            vis.add(node)
            for it in adj[node]:
                if it not in vis:
                    dfs(adj,vis,it)

        adj = {i:[] for i in range(n)}

        for n1,n2 in connections:
            adj[n1].append(n2)
            adj[n2].append(n1)
        
        print(adj)

        components = 0
        vis = set() # []

        for i in range(len(adj)):
            if i not in vis:
                dfs(adj,vis,i)
                components+=1
        return (components)
