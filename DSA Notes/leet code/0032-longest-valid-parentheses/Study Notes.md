# Longest Valid Parentheses

## Question

Find the length of the longest contiguous balanced parentheses substring.

[Original question](https://leetcode.com/problems/longest-valid-parentheses)

[Statement saved with the submission](../../../leet%20code/0032-longest-valid-parentheses/README.md)

## Solution

Store indices, with −1 as the initial boundary. On a close, pop an opener; an empty stack means this closer becomes the new boundary. Otherwise the current index minus the stack top gives the valid suffix length.

## Complexity

O(n) time and O(n) stack space.

## Submitted code

### 0032-longest-valid-parentheses.cpp

```cpp
class Solution {
public:
    int longestValidParentheses(string s) {
        stack<int> st;
        st.push(-1);
        int max_len = 0;

        for (int i = 0; i < s.length(); i++) {
            if (s[i] == '(') {
                st.push(i);
            } else {
                st.pop();
                if (st.empty()) {
                    st.push(i);
                } else {
                    max_len = max(max_len, i - st.top());
                }
            }
        }

        return max_len;        
    }
};
```

## My notes
