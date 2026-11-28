class Solution {
public:
    int longestConsecutive(vector<int>& nums) {

        unordered_set<int>s(nums.begin(),nums.end());

        int best = 0;
        for(int i:nums){
            if(!s.count(i-1)){
                //int curr = i;
                int length=1;
                while(s.count(i+1)){
                    i++;
                    length++;

                }
                if(length>best){
                    best=length;
                }

                
            }
        }
        return best;
    }
};
