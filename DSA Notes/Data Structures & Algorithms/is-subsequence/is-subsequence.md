<!-- dsa-vault c84f0890b45ce8cc99cde3579a17226e415d502eb1ea9a6148d55649e0c7319c -->
# Is Subsequence

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/is-subsequence`

## Submissions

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
