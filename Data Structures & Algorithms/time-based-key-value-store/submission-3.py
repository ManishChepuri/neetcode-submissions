class TimeMap:

    def __init__(self):
        self.keys = collections.defaultdict(list) # keys to arr of timestamps

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.keys[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        times = self.keys[key]
        if not times:
            return ""
        # Do binary search on the times
        l, r = 0, len(times) - 1
        while l < r:
            mid = (l + r) // 2 + 1
            if times[mid][0] > timestamp:
                r = mid - 1
            else:
                l = mid

        resTimestamp, value = times[l]
        
        return value if resTimestamp <= timestamp else ""


        
