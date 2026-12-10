<!-- dsa-vault 4e737d3e7b0fe2078d9e4389340d91547c9b25e2e0adc2d61abe43a4c46efc61 -->
# Longest Common Prefix

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/longest-common-prefix`

## Submissions

### submission-1.cpp

```cpp
class Solution {
public:
    string longestCommonPrefix(vector<string>& strs) {
        string p=strs[0];
        for(int i=1;i<strs.size();i++)
        {
            while(strs[i].find(p)!=0)
            {
                p.pop_back();
            }
        }
        return p;
        
        
        
    }
};
```
