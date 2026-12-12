# Evaluate Reverse Polish Notation

## Question

Evaluate an expression with operators after their operands.

[Original question](https://neetcode.io/problems/evaluate-reverse-polish-notation/question)

## Solution

Push numbers, pop two operands for every operator, and push the result. The first pop is the right operand, which matters for subtraction and division.

## Complexity

O(n) time and O(n) stack space.

## Submitted code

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

## My notes
