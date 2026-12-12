# Longest Substring Without Repeating Characters

## Question

Find the maximum length of a contiguous substring containing unique characters.

[Original question](https://neetcode.io/problems/longest-substring-without-duplicates/question)

## Solution

The submitted inner loop builds a fresh set for each start and stops at the first repeated character. Its comment describes the duplicate check before inserting.

## Complexity

O(n × min(n, alphabet size)) expected time and O(min(n, alphabet size)) space.

## Submitted code

### submission-9.cpp

```cpp
class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        int res=0;
       for(int i=0;i<s.size();i++)
       {
        unordered_set<char> cset;
        for(int j=i;j<s.size();j++)
        {
            if(cset.find(s[j])!=cset.end())// if it is there in the set then it skips if it is not there in the set then it is inserted 
            {
                break;
            }
            cset.insert(s[j]);
        }
        res=max(res,(int)cset.size());
       }
       return res;


    }
};
```

### submission-13.cpp

```cpp
class Solution {
public:
    int lengthOfLongestSubstring(string s) {
      int n=s.size(),res=0;
      for(int i=0;i<n;i++)
      {
        unordered_set<char> st;
        for(int j=i;j<n;j++)
        {
            if(st.find(s[j])!=st.end())
            {
                break;
            }
            st.insert(s[j]);


        }
        res=max(res,(int)st.size());

      }
return res;

    }
};
```

## My notes
