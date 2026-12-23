class TimeMap:

    def __init__(self):
        self.timemap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.timemap: 
            self.timemap[key] = [[value,timestamp]]
        else: 
            self.timemap[key].append([value,timestamp])

    def get(self, key: str, timestamp: int) -> str:
        # if the timestamp doesnt exits, return the most recent timestamp
        res = ""
        
        if key not in self.timemap:
            return res
        time_map_vals = self.timemap[key]
        
        # here we can do a binary search 
        left , right = 0, len(time_map_vals) -1 

        while left <= right: 
            mp = (left + right) // 2
            val, timestamp_prev = time_map_vals[mp]

            if timestamp_prev == timestamp:
                return val 
            elif timestamp_prev <= timestamp:
                res = val
            left = mp + 1        
        return res
