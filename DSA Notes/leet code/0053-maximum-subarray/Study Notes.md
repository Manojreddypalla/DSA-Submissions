# Maximum Subarray

## Question

Return the maximum sum of a nonempty contiguous subarray.

[Original question](https://leetcode.com/problems/maximum-subarray)

[Statement saved with the submission](../../../leet%20code/0053-maximum-subarray/README.md)

## Solution

The recurrence attempts to extend the previous best ending sum or start over at the current value. Both local accumulators are uninitialized in this submission, so reading them is undefined behavior. Initialize both from the first value and start at index one, or compare with the other archived attempt.

## Complexity

The intended Kadane algorithm takes O(n) time and O(1) auxiliary space.

## Submitted code

### 0053-maximum-subarray.cpp

```cpp
class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        int maxs;
        int sum;

        for(int i=0;i<nums.size();i++)
        {
            sum=max(nums[i],sum+nums[i]);
            maxs=max(sum,maxs);
        }
        return maxs;


    }
};
```

## My notes
