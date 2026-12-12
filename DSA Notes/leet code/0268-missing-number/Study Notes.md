# Missing Number

## Question

Find the absent value from the range 0 through n.

[Original question](https://leetcode.com/problems/missing-number)

[Statement saved with the submission](../../../leet%20code/0268-missing-number/README.md)

## Solution

Subtract the observed sum from n(n+1)/2. The formula assumes all other values appear exactly once.

## Complexity

O(n) time and O(1) auxiliary space.

## Submitted code

### 0268-missing-number.cpp

```cpp
#include<bits/stdc++.h>
class Solution {
public:
    int missingNumber(vector<int>& nums) {
        
        int sum=accumulate(nums.begin(),nums.end(),0);
        int n=nums.size();
       int exp = n*(n+1)/2;
        return exp-sum;
       
    }
};
```

## My notes
