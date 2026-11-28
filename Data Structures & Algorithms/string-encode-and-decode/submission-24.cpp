class Solution {
public:

    string encode(vector<string>& strs) {
    string res;

    for (string i:strs){
       res+= to_string(i.size())+"#"+i;
    }
    return res;

    }

    vector<string> decode(string s) {
        vector<string> res;
        int i=0;
        int j;
        while (i < s.size()){
            j = i;
            while (s[j]!='#'){
                j++;
            }
            int length = stoi(s.substr(i, j - i));
            res.push_back(s.substr(j+1,length));
            i = j+1+length;
        }

        return res;

    
    }
};
