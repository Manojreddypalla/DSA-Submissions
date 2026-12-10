<!-- dsa-vault f317fdb5630ce0d3d6f4407581311c9e8925eaa977cddac3324e6e734df6767e -->
# Min Cost Climbing Stairs

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/min-cost-climbing-stairs`

## Submissions

### submission-4.cpp

```cpp
class Solution {
public:
    int minCostClimbingStairs(vector<int>& cost) {
        int size=cost.size();
        vector<int> dp(size);
        dp[0]=cost[0];
        dp[1]=cost[1];

        for(int i=2;i<size;i++)
        {
            dp[i]=cost[i]+min(dp[i-1],dp[i-2]);

        }
        return min(dp[size-1],dp[size-2]);
    }
};
```
