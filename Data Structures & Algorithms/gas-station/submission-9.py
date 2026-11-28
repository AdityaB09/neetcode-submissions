class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1
        index = 0
        costly = 0
        
        for i in range(len(gas)):
            costly += gas[i]-cost[i]
            if costly < 0:
                costly = 0
                index = i+1
        return index

        