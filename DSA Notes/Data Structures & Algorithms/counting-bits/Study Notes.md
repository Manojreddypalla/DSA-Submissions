# Counting Bits

## Question

Return the number of set bits for every integer from zero through n.

[Original question](https://neetcode.io/problems/counting-bits/question)

## Solution

A right shift removes the least significant bit. Use the previously computed count at i shifted right plus the removed bit.

## Complexity

O(n) time, O(n) result space.

## Submitted code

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

## My notes
