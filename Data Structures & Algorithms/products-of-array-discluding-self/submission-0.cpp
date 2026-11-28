class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) {
        int n =  nums.size();
        vector<int> prev(n);
        vector<int> suff(n);
        vector<int> res(n);

        prev[0] = 1;
        suff[nums.size()-1]=1;

        for ( int i=1; i < nums.size();i++){
            prev[i] = prev[i-1]*nums[i-1];

        }
        for ( int i=n-2; i>=0;i--){
             suff[i] = suff[i+1]*nums[i+1];

        }
        for (int i=0; i < nums.size();i++){
             res[i] = prev[i]*suff[i];
        }
        return res;
    }
};
