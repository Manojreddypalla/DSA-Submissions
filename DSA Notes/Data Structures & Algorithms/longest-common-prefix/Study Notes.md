# Longest Common Prefix

## Question

Find the longest beginning shared by every input string.

[Original question](https://neetcode.io/problems/longest-common-prefix/question)

## Solution

Start with the first word and shorten the candidate until each later word finds it at position zero. The repeated find calls may search beyond the first position.

## Complexity

O(L) auxiliary space for the candidate; runtime includes repeated substring searches.

## Submitted code

### submission-1.cpp

```cpp
class Solution {
public:
    string longestCommonPrefix(vector<string>& strs) {
        string p=strs[0];
        for(int i=1;i<strs.size();i++)
        {
            while(strs[i].find(p)!=0)
            {
                p.pop_back();
            }
        }
        return p;
        
        
        
    }
};
```

## My notes
