class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        stack = ["JFK"]
        tickets.sort(reverse=True)
        res = []

        graph = collections.defaultdict(list)

        for a, b in tickets:
            graph[a].append(b)

        while stack:
            loc = stack.pop()

            if graph[loc]:
                stack.append(loc)
                stack.append(graph[loc].pop())
            else:
                res.append(loc)
        
        return res[::-1]
