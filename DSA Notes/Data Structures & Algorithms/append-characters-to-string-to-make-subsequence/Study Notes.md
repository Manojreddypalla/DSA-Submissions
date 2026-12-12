# Append Characters to Make a Subsequence

## Question

Find the fewest characters to append to s so that t can be read as a subsequence.

[Original question](https://neetcode.io/problems/append-characters-to-string-to-make-subsequence/question)

## Solution

Scan s while advancing a second pointer only when its current character matches the next character in t. Greedy earliest matching leaves the most room for later matches. Append the unmatched suffix of t.

## Complexity

O(|s|) time and O(1) auxiliary space.

## Submitted code

### submission-3.cpp

```cpp
class Solution {
public:
    int appendCharacters(string s, string t) {
        int i=0,j=0;
        if(s.size()&& t.size()==0)
        {
            return 0;
        }
        while(i<s.size() && j<t.size())
        {
            if(s[i]==t[j]){
                j++;
            }
            i++;
        }
        return t.size()-j;
        
    }
};
```

## My notes
