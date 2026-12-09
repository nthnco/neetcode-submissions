class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        cur = [0] * 3
        for t in triplets:
            v_0, v_1, v_2 = t[0], t[1], t[2]
            if v_0 > target[0] or v_1 > target[1] or v_2 > target[2]:
                continue
            cur[0] = max(cur[0], v_0)
            cur[1] = max(cur[1], v_1)
            cur[2] = max(cur[2], v_2)
            if cur == target:
                return True
        return cur == target

        