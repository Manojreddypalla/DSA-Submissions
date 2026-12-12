# Minimum Size Subarray Sum

## Question

Find the shortest contiguous subarray of positive numbers with sum at least the target.

[Original question](https://neetcode.io/problems/minimum-size-subarray-sum/question)

## Solution

Expand right to increase the sum. Whenever the window qualifies, record its size and shrink from the left until it stops qualifying. Positivity is what makes these pointer moves valid.

## Complexity

O(n) time and O(1) auxiliary space.

## Submitted code

### submission-0.cpp

```cpp
class Solution {
public:
    int minSubArrayLen(int target, vector<int>& nums) {
        int left=0;
        int sum =0;
        int ans=INT_MAX;
        for(int right=0;right<nums.size();right++)
        {
            sum+=nums[right];
        
        while(sum>=target)
        {
            ans=min(ans,right-left+1);
            sum=sum-nums[left];
            left++;


        }

        }
        if(ans==INT_MAX)
        {
            return 0;
        }
        return ans;
    }
};
```

## My notes
