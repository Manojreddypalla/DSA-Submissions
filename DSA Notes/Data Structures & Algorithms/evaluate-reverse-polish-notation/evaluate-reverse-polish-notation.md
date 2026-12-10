<!-- dsa-vault a733d6cfe17d7861b5c5fb698bc7c41add4820799102410316a906c307627455 -->
# Evaluate Reverse Polish Notation

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/evaluate-reverse-polish-notation`

## Submissions

### submission-2.cpp

```cpp
class Solution {
public:
    int evalRPN(vector<string>& tokens) {
        stack<int> st;
        for(auto m:tokens)
        {
            if(m=="+")
            {
                int a = st.top(); st.pop();
                int b=st.top();st.pop();
                st.push(a+b);
            }
            else if(m=="-")
            {
                int a=st.top();st.pop();
                int b=st.top();st.pop();
                st.push(b-a);

            }
            else if(m=="*")
            {
                 int a=st.top();st.pop();
                int b=st.top();st.pop();
                st.push(a*b);
            }
            else if(m=="/")
            {
                 int a=st.top();st.pop();
                int b=st.top();st.pop();
                st.push(b/a);

            }
            else{
                st.push(stoi(m));
            }
        }
        return st.top();
    }
};
```
