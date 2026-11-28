class Solution {
public:
    int maxArea(vector<int>& height) {

        int l=0;
        int r=height.size()-1;
        int maxim = 0;
        while(l<r){
            
            int area = min(height[l],height[r])*(r-l);
            maxim = max(maxim,area);
            if(height[l]>=height[r]){
                r--;
            }else if(height[l]<height[r]){
                l++;
            }
            
        }
        return maxim;
    }
};
