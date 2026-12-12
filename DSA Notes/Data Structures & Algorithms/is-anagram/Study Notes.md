# Valid Anagram

## Question

Check whether two words have the same characters with the same frequencies.

[Original question](https://neetcode.io/problems/is-anagram/question)

## Solution

Reject unequal lengths, build one frequency map per word, and compare the maps. Equal length alone is insufficient.

## Complexity

Expected O(n) time, O(k) space for k distinct characters.

## Submitted code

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

## My notes
