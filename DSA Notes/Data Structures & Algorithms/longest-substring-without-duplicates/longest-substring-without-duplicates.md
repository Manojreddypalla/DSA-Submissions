<!-- dsa-vault 40bd016fd86015697d1b80f8def3b8de4f2ebbb33a7571f6d206370a9e7a4f19 -->
# Longest Substring Without Duplicates

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/longest-substring-without-duplicates`

## Submissions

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
