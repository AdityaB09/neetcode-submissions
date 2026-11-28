class Solution {
public:
    int carFleet(int target, vector<int>& position, vector<int>& speed) {
        vector<pair<double,double>> res;
        for(int i=0;i<position.size(); i++){
            res.push_back({position[i],speed[i]});
        }
        sort(res.rbegin(),res.rend());
        int fleets;
        fleets = 1;
        double prevTime = (double) (target - res[0].first) / res[0].second;

        for(int i=1;i<res.size();i++){
            double currTime = (double) (target - res[i].first) / res[i].second;
            if(currTime > prevTime){
                fleets++;
                prevTime=currTime;
            }
        }
        return fleets;
    }
};
