# Valid Parentheses

## Question

Check whether brackets are balanced, correctly typed, and nested.

[Original question](https://neetcode.io/problems/validate-parentheses/question)

## Solution

Push opening brackets. For each closer, match the stack top against the expected opening. An empty stack at the end means every opening was closed.

## Complexity

O(n) time and O(n) stack space.

## Submitted code

### submission-1.cpp

```cpp
class Solution {
public:
    bool isValid(string s) {
        stack<char> ST;
        unordered_map<char,char> check ={
            {
                {')','('},
                {'}','{'},
                {']','['}
            }
        };




        for(auto c:s)
        {
            if(check.count(c))
            {
                if(!ST.empty() && ST.top()==check[c])
                {
                    ST.pop();
                }
                else{
                    return false;
                }
            }

            else {
                ST.push(c);
            }

        }
        return ST.empty();
    }
};
```

### submission-2.cpp

```cpp
class Solution {
public:
    bool isValid(string s) {
        stack<char> ST;
        unordered_map<char,char> check ={
            {
                {')','('},
                {'}','{'},
                {']','['}
            }
        };




        for(auto c:s)
        {
            if(check.count(c))
            {
                if(!ST.empty() && ST.top()==check[c])
                {
                    ST.pop();
                }
                else{
                    return false;
                }
            }

            else {
                ST.push(c);
            }

        }
        return ST.empty();
    }
};
```

## My notes
