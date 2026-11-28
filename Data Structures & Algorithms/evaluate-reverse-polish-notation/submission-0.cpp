class Solution {
public:
    int evalRPN(vector<string>& tokens) {

        int a;
        int b;
        int res = 0;
        std::stack<int> st;

        for(string i:tokens){
           if(i=="+"){
            a=st.top(); st.pop();
            b=st.top(); st.pop();
            st.push(b+a);

           }else if(i=="-"){
a=st.top(); st.pop();
            b=st.top(); st.pop();
            st.push(b-a);

           }else if(i=="*"){
            a=st.top(); st.pop();
            b=st.top(); st.pop();
            st.push(b*a);
            
           }else if(i=="/"){
            a=st.top(); st.pop();
            b=st.top(); st.pop();
            st.push(b/a);
           }else{
            st.push(stoi(i));
           }

        }

        return st.top();
        
    }
};
