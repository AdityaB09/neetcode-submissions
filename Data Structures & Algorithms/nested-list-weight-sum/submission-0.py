class Solution:
    def depthSum(self, nestedList: List[NestedInteger]) -> int:
        def dfs(curr_list: List[NestedInteger], depth: int) -> int:
            total = 0
            for nested in curr_list:
                if nested.isInteger():
                    total += nested.getInteger() * depth
                else:
                    total += dfs(nested.getList(), depth + 1)
            return total

        return dfs(nestedList, 1)