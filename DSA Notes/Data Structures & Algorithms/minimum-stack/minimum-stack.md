<!-- dsa-vault 96de4bfccb1489a688fd23e5724f50bb652281b906d12c52484b46e9631108d0 -->
# Minimum Stack

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/minimum-stack`

## Submissions

### submission-3.cpp

```cpp
class MinStack {
public:
    stack<int> st;
    MinStack() {
        
    }
    
    void push(int val) {
        st.push(val);
    }
    
    void pop() {
        st.pop();
    }
    
    int top() {
       return st.top();
        
    }
    
    int getMin() {
        stack<int> temp;
        int m=st.top();
        while(st.size())
        {
            m=min(m,st.top());
            temp.push(st.top());
            st.pop();
            
        }
        while(temp.size())
        {
            st.push(temp.top());
            temp.pop();
        }
        return m;
        
    }
};
```
