class TimeMap:

    def __init__(self):
        self.cache = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.cache:
            self.cache[key] = []
        self.cache[key].append([value,timestamp])
        

    def get(self, key: str, timestamp: int) -> str:
        vals = self.cache.get(key,[])
        r = len(vals) - 1
        l = 0
        res = ""
        while l <=r:
            m = (l+r)//2
            if timestamp >= vals[m][1]:
                res = vals[m][0]
                l = m + 1
            else:
                r = m-1
        return res
        
