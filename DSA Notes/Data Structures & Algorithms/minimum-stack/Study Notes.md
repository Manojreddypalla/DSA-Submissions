# Min Stack

## Question

Design a stack that supports retrieving the current minimum alongside standard operations.

[Original question](https://neetcode.io/problems/minimum-stack/question)

## Solution

The submission depends on a temporary stack: it empties the original while finding the minimum, then restores it. A parallel minimum per depth would meet a constant-time minimum requirement.

## Complexity

Push, pop and top are O(1). Submitted getMin costs O(n) time and O(n) temporary space.

## Submitted code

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

## My notes
