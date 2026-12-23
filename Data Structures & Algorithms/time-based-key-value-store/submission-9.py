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
        time_map_vals = self.timemap[key]
        print(time_map_vals)
        if not time_map_vals: 
            return res
        for value, timestamp_prev in time_map_vals: 
            if timestamp_prev == timestamp:
                return value
            elif timestamp_prev <= timestamp: 
                res = value
        return res
