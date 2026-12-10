<!-- dsa-vault 1353a433a649affbfccbf24bf927ce684bc4c5b015a0f1e8504f5b267f8d32f1 -->
# Counting Bits

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/counting-bits`

## Submissions

### submission-1.cpp

```cpp
class Solution {
public:
    vector<int> countBits(int n) {
        vector<int>dp(n+1);
        for(int i=0;i<=n;i++)
        {
            dp[i]=dp[i>>1]+(i&1);
        }
        return dp;
        
    }
};
```
