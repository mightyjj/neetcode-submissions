class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        if not tickets:
            return None
        
        tickets.sort(reverse=True)
        graph = collections.defaultdict(list)

        for src, dst in tickets:
            graph[src].append(dst)
        
        stack = []
        stack.append("JFK")
        res = []

        while stack:
            loc = stack.pop()

            if graph[loc]:
                stack.append(loc)
                stack.append(graph[loc].pop())
            else:
                res.append(loc)
        
        return res[::-1]