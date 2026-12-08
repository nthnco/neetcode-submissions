class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        #Input: 
        #gas = [1,2,3,4], 
        #cost =[2,2,4,1]
        if sum(gas) < sum(cost):
            return -1
        diff = [gas[i] - cost[i] for i in range(len(gas))]
        ans = 0
        total = 0

        for i in range(len(diff)):
            total += gas[i] - cost[i]
            if total < 0:
                total = 0
                ans = i + 1
        return ans

            

