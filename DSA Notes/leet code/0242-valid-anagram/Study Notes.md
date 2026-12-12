# Valid Anagram

## Question

Decide whether two strings can be rearranged to match.

[Original question](https://leetcode.com/problems/valid-anagram)

[Statement saved with the submission](../../../leet%20code/0242-valid-anagram/README.md)

## Solution

After rejecting unequal lengths, sort both strings and compare corresponding positions. Sorted equality is equivalent to equal character multiplicities.

## Complexity

O(n log n) time and O(n) storage for copies passed by value.

## Submitted code

### 0242-valid-anagram.cpp

```cpp
class Solution {
public:
    bool isAnagram(string s, string t) {
        if(s.size()!=t.size())
        {
            return false;
        }
        sort(s.begin(),s.end());
        sort(t.begin(),t.end());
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
        return false;


        
    }
};
```

## My notes
