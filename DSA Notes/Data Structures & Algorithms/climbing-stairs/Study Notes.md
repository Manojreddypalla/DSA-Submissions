# Climbing Stairs

## Question

Count the ways to reach step n using moves of one or two steps.

[Original question](https://neetcode.io/problems/climbing-stairs/question)

## Solution

The last move came from step i−1 or i−2, so add those counts. One way to stay at step zero makes the recurrence work for step two. The submitted initialization assumes n is at least one.

## Complexity

O(n) time and O(n) auxiliary space.

## Submitted code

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

## My notes
