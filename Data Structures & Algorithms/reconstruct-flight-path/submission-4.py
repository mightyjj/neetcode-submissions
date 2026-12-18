class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        tickets.sort(reverse=True)

        graph = collections.defaultdict(list)

        for a, b in tickets:
            graph[a].append(b)
        
        res = []
        stack = ["JFK"]

        while stack:
            loc = stack.pop()

            if graph[loc]:
                stack.append(loc)
                stack.append(graph[loc].pop())
            else:
                res.append(loc)
            
        return res[::-1]