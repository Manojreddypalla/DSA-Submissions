<!-- dsa-vault d5265f7f06f20b08d547119ed45d67faf0127b72fbc2b7f9a69a4a0565e96302 -->
# Longest Repeating Substring With Replacement

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/longest-repeating-substring-with-replacement`

## Submissions

### submission-0.cpp

```cpp
class Solution {
public:
    int characterReplacement(string s, int k) {
        int res = 0;
        for (int i = 0; i < s.size(); i++) {
            unordered_map<char, int> count;
            int maxf = 0;
            for (int j = i; j < s.size(); j++) {
                count[s[j]]++;
                maxf = max(maxf, count[s[j]]);
                if ((j - i + 1) - maxf <= k) {
                    res = max(res, j - i + 1);
                }
            }
        }
        return res;
    }
};
```
