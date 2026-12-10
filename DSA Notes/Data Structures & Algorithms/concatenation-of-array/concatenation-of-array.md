<!-- dsa-vault b666d625d51a1c4dc15c3a3f0760d7003340ec1fc0d93f39a4376aa16df0786b -->
# Concatenation Of Array

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/concatenation-of-array`

## Submissions

### submission-1.cpp

```cpp
class Solution {
public:
    vector<int> getConcatenation(vector<int>& nums) {
        vector<int>res(nums.begin(),nums.end());
        for(auto n:nums)
        {
            res.push_back(n);
        }
        return res;
    }
};
```
