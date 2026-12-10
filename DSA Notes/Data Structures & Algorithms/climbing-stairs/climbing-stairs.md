<!-- dsa-vault b5e31cded26e73e095f5eccf484d8194bb9b2bd1f400383a2a71e35439c79f37 -->
# Climbing Stairs

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/climbing-stairs`

## Submissions

### submission-3.cpp

```cpp
class Solution {
public:
    int climbStairs(int n) {
        vector<int> dp(n+1);
        dp[0]=1;
        dp[1]=1;

        for(int i=2;i<=n;i++)
        {
            dp[i]=dp[i-1]+dp[i-2];
        }
        return dp[n];
    }
};
```
