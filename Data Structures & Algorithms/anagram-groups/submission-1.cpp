class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {

        unordered_map<string, vector<string>> m;
        vector<vector<string>> res;

        for (string n:strs){

            vector<int> count(26,0);
            for(int i:n){
            count[i-'a']++;
            }
        string key;
        for (int j:count){
         key += "#" + to_string(j);
        }
        
        m[key].push_back(n);
        
        

        
    }
    for (auto p:m){
            res.push_back(p.second);
        }
    return res;
    }
};
