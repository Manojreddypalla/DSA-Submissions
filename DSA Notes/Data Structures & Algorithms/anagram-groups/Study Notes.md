# Group Anagrams

## Question

Partition the input words by letter multiplicity. Group and member order do not matter.

[Original question](https://neetcode.io/problems/anagram-groups/question?list=neetcode150)

## Solution

Both attempts sort a copy of each word as a hash-map key and store the original word in that bucket. Equal sorted keys mean the words contain identical letter counts. For example, act and cat share act, while dog gets its own bucket. Submission 0 avoids copying each input word during iteration; submission 5 also copies each map entry when building the result.

## Complexity

Expected O(n + Σ L log(L + 1)) time and O(n + Σ L) space including stored words.

## Trace

For ["act", "dog", "cat", "god", ""], the keys are act, dgo, act, dgo, and the empty string. This produces three groups, and the empty string is a valid key.

Why would storing only the sorted words lose information?

## Submitted code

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

## My notes
