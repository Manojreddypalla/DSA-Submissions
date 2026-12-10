<!-- dsa-vault 98d8d3de2ef32c364a7ba226001011fb5d9f5b2096be8fd9850fedd92df0725f -->
# Anagram Groups

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/anagram-groups`

## Submissions

### submission-0.cpp

```cpp
class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        unordered_map<string, vector<string>> res;
        for(const auto& s:strs)
        {
            string ss=s;
            sort(ss.begin(),ss.end());
            res[ss].push_back(s);
        }
        vector<vector<string>> results;
        for(auto & pair :res)
        {
            results.push_back(pair.second);
        }
        return results;
        
    }
};
```

### submission-5.cpp

```cpp
class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        unordered_map<string,vector<string>> mp;
        for(auto m:strs)
        {
            string ss=m;
            sort(ss.begin(),ss.end());
            mp[ss].push_back(m);
            
        }

        vector<vector<string>> st;
        for(auto mm:mp){
            st.push_back(mm.second);
        }
        return st;
    }
};
```
