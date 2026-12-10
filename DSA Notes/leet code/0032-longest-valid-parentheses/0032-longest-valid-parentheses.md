<!-- dsa-vault 2b2d4879d58f4d6510cc52d6398f52d6049a4a584454d91eed4e156f8e24d63a -->
# 0032 Longest Valid Parentheses

[Course home](../../Start%20Here.md) · [leet code](../_Index.md)

Repository folder: `leet code/0032-longest-valid-parentheses`

## Problem statement

**[32. Longest Valid Parentheses](https://leetcode.com/problems/longest-valid-parentheses)**

**Hard**

---

Given a string containing just the characters `'('` and `')'`, return *the length of the longest valid (well-formed) parentheses* *substring*.

**Example 1:**

```
Input: s = "(()"
Output: 2
Explanation: The longest valid parentheses substring is "()".
```

**Example 2:**

```
Input: s = ")()())"
Output: 4
Explanation: The longest valid parentheses substring is "()()".
```

**Example 3:**

```
Input: s = ""
Output: 0
```

**Constraints:**

* `0 <= s.length <= 3 * 10⁴`
* `s[i]` is `'('`, or `')'`.

## Submissions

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
