class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        #xyxxyzbzbbisl
        res = []
        idx_map = {}
        start, end = 0,0
        visited = set()
        for idx, ch in enumerate(s):
            idx_map[ch] = idx
        for idx, ch in enumerate(s):
            end = max(end, idx_map[ch])
            if idx == end:
                res.append(end - start + 1)
                start = idx + 1
        return res





            

        