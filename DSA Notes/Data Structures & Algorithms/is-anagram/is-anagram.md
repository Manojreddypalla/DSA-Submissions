<!-- dsa-vault 7e6749f463315eec1c4fb52868d62432be1eea85e145c3c69cbc770dc1844a3e -->
# Is Anagram

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/is-anagram`

## Submissions

### submission-9.cpp

```cpp
class Solution {
public:
    bool isAnagram(string s, string t) {
        sort(s.begin(),s.end());
        sort(t.begin(),t.end());
    if(s.size()!=t.size())
    {
        return false;
    }
    int j=0;
    for(int i=0;i<s.size();i++)
    {
        if(s[i]==t[i])
        {
            j++;
        }
        
    }
    if(j==s.size())
    {
        return true;
    }
    else{
        return false;
    }
      
    }
    
};
```

### submission-13.cpp

```cpp
class Solution {
public:
    bool isAnagram(string s, string t) {
        sort(s.begin(),s.end());
        sort(t.begin(),t.end());
    if(s.size()!=t.size())
    {
        return false;
    }
    int j=0;
    for(int i=0;i<s.size();i++)
    {
        if(s[i]==t[i])
        {
            j++;
        }
        
    }
    if(j==s.size())
    {
        return true;
    }
    else{
        return false;
    }
      
    }
    
};



```

### submission-19.cpp

```cpp
class Solution {
public:
    bool isAnagram(string s, string t) {
        if(s.size()!=t.size())
        {
            return false;
        }

        unordered_map<char,int>mm1;
        unordered_map<char,int>mm2;
        for(int i=0;i<s.size();i++)
        {
            mm1[s[i]]++;
            mm2[t[i]]++;
        }

        return mm1==mm2;
    }
};
```

### submission-20.cpp

```cpp
class Solution {
public:
    bool isAnagram(string s, string t) {
        if(s.size()!=t.size())
        {
            return false;
        }

        unordered_map<char,int>mm1;
        unordered_map<char,int>mm2;
        for(int i=0;i<s.size();i++)
        {
            mm1[s[i]]++;
            mm2[t[i]]++;
        }

        return mm1==mm2;
    }
};
```
