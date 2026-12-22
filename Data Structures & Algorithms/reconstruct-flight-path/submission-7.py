class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        stack = []
        stack.append("JFK")

        tickets.sort(reverse=True)
        graph = collections.defaultdict(list)

        for src, dst in tickets:
            graph[src].append(dst)
        
        res = []

        while stack:
            loc = stack.pop()

            if graph[loc]:
                stack.append(loc)
                stack.append(graph[loc].pop())
            else:
                res.append(loc)
        
        return res[::-1]