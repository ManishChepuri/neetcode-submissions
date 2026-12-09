class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # Make adjList
        adjList = collections.defaultdict(set)
        inDeg = collections.defaultdict(int)
        for a, b in prerequisites:
            adjList[b].add(a)
            inDeg[a] += 1
        
        queue = deque()
        for c in range(numCourses):
            if not inDeg.get(c, 0):
                queue.append(c)
        
        ordering = []
        while queue:
            b = queue.popleft()
            ordering.append(b)

            for a in adjList[b]:
                inDeg[a] -= 1
                if inDeg[a] == 0:
                    queue.append(a)
        
        return ordering if len(ordering) == numCourses else []

