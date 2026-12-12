# Min Cost Climbing Stairs

## Question

Minimize the fees paid to reach the top when one or two steps can be taken at a time.

[Original question](https://neetcode.io/problems/min-cost-climbing-stairs/question)

## Solution

Store the cheapest paid cost of landing on each step. Add its fee to the smaller of the two preceding costs. Either last step can lead to the top.

## Complexity

O(n) time and O(n) auxiliary space.

## Submitted code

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

## My notes
