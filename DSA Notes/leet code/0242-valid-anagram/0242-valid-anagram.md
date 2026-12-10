<!-- dsa-vault 8c91317bbe129e59fd6d3b957718b260d3a621668696e935939c38aad988fd8e -->
# 0242 Valid Anagram

[Course home](../../Start%20Here.md) · [leet code](../_Index.md)

Repository folder: `leet code/0242-valid-anagram`

## Problem statement

**[242. Valid Anagram](https://leetcode.com/problems/valid-anagram)**

**Easy**

---

Given two strings `s` and `t`, return `true` if `t` is an anagram of `s`, and `false` otherwise.

**Example 1:**

**Input:** s = "anagram", t = "nagaram"

**Output:** true

**Example 2:**

**Input:** s = "rat", t = "car"

**Output:** false

**Constraints:**

* `1 <= s.length, t.length <= 5 * 10⁴`
* `s` and `t` consist of lowercase English letters.

**Follow up:** What if the inputs contain Unicode characters? How would you adapt your solution to such a case?

## Submissions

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
