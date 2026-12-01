class TimeMap:

    def __init__(self):
        self.cache = {} # string : (val, timestamp)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.cache.setdefault(key, []).append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        res = ""

        values = self.cache.get(key, [])

        l, r = 0, len(values) - 1

        while l <= r:
            m = (r + l) // 2
            if values[m][1] < timestamp:
                res = values[m][0]
                l = m + 1
            elif values[m][1] > timestamp:
                r = m - 1
            else:
                return values[m][0]

        return res
        

