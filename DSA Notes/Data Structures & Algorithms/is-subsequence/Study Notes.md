# Is Subsequence

## Question

Check whether s can be obtained by deleting some characters from t without reordering.

[Original question](https://neetcode.io/problems/is-subsequence/question)

## Solution

Scan t once, advancing the s pointer only on a match. Success means every character in s was consumed in order.

## Complexity

O(|t|) time and O(1) auxiliary space.

## Submitted code

### submission-1.cpp

```cpp
class Solution {
public:
    bool isSubsequence(string s, string t) {
    if(s.size()==0)
    {
        return true;
    }
    else if (s.size()==0)
    {
        return false;
    }

    int i=0,j=0;

    while(i < s.size() && j < t.size())
    {
        if(s[i]==t[j]) 
            {
            i++;
            }
            j++;
    }
    


return i==s.size();


    }

     
        
   
};
```

### submission-2.cpp

```cpp
class Solution {
public:
    bool isSubsequence(string s, string t) {
    if(s.size()==0)
    {
        return true;
    }
    else if (s.size()==0)
    {
        return false;
    }

    int i=0,j=0;

    while(i < s.size() && j < t.size())
    {
        if(s[i]==t[j]) 
            {
            i++;
            }
            j++;
    }
    


return i==s.size();


    }

     
        
   
};
```

## My notes
