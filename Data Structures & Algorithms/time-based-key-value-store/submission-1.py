class TimeMap:

    def __init__(self):
        self.tmap = {}
        self.logMap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.tmap[(key, timestamp)] = value
        if key not in self.logMap:
            self.logMap[key] = []
        self.logMap[key].append(timestamp)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.logMap:
            return ""
        log = self.logMap[key]
        l, r = 0, len(log) - 1
        ts = -1
        while l <= r:
            mid = (l + r) // 2
            if timestamp > log[mid]:
                ts = log[mid]
                l = mid + 1
            elif timestamp < log[mid]:
                r = mid - 1
            else:
                ts = log[mid]
                break
        
        if ts == -1:
            return ""
        return self.tmap[(key, ts)]
        
