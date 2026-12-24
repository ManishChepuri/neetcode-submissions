class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adjList = collections.defaultdict(list)

        for u, v in edges:
            adjList[u].append(v)
            adjList[v].append(u)

        visited = set()
        cycleEdges = set()
        def dfs(node, prev):
            if node in visited: # Cycle is found
                cycleEdges.add((node, prev))
                return node # This is the start of the cycle
            
            visited.add(node)
            
            for edge in adjList[node]:
                if edge == prev: # don't go back to prev node
                    continue
                if cycleStart := dfs(edge, node):
                    if cycleStart != node:
                        cycleEdges.add((node, prev))
                        return cycleStart
                    else:
                        return prev
        
        dfs(edges[0][0], None)

        for u, v in reversed(edges):
            if (u, v) in cycleEdges or (v, u) in cycleEdges:
                return [u, v]

        # TC: O(v + e)
        # SC: O(v + e)

        



            