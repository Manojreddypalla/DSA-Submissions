# Group Anagrams

## Question

Group words whose letters have identical multiplicities.

[Original question](https://leetcode.com/problems/group-anagrams)

[Statement saved with the submission](../../../leet%20code/0049-group-anagrams/README.md)

## Solution

Sort a copy of each string and use it as a map key, then append the original word to its bucket. Words with the same sorted copy necessarily have the same letter counts.

## Complexity

Expected O(n + Σ L log(L+1)) time and O(n + Σ L) space including stored words.

## Submitted code

### 0049-group-anagrams.cpp

```cpp
class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
         unordered_map<string, vector<string>> res;
         for(const auto & s:strs)
         {
            string ss=s;
            sort(ss.begin(),ss.end());
            res[ss].push_back(s);
         }
         vector<vector<string>> results;
         for(auto&p:res)
         {
            results.push_back(p.second);
         }
         return results;
        
    }
};
```

## My notes
