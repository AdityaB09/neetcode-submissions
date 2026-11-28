class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1

        n=0
        res1=0
        for i in range(len(gas)):
            n += gas[i]-cost[i]
            if n<0:
                n = 0
                res1 = i + 1
            
            

        return res1
        