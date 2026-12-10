<!-- dsa-vault 1dd8db21ec5a106e9aa946511e23b84b2781491e155fb261066de0d07af0ade5 -->
# Validate Parentheses

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/validate-parentheses`

## Submissions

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
