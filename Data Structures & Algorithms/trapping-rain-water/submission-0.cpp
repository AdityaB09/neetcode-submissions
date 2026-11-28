class Solution {
public:
    int trap(vector<int>& height) {

        int l =0;
        int r = height.size() - 1;
        int res = 0;
        int leftMax = max(height[l],leftMax);
        int rightMax = max(height[r],rightMax);
        while(l<r){

        
        
        if(leftMax > rightMax){
r--;
rightMax = max(height[r],rightMax);
res+= rightMax- height[r];


        }else{
            l++;
leftMax = max(height[l],leftMax);
res+= leftMax- height[l];
        }





        }
return res;
        
    }
};
