class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        unordered_set<int> m;
        for (int n:nums){
           if (m.count(n)){
            return true;
           }
           m.insert(n);
        }
        return false;
    }
};