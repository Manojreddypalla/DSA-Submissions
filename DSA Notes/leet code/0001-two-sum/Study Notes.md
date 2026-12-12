# Two Sum

## Question

Return the two distinct indices whose values add to the target.

[Original question](https://leetcode.com/problems/two-sum)

[Statement saved with the submission](../../../leet%20code/0001-two-sum/README.md)

## Solution

Try each first index with only later second indices. This visits each unordered pair exactly once. A complement hash map is an alternative when extra space is available.

## Complexity

O(n²) time and O(1) auxiliary space for the submission.

## Submitted code

### 0001-two-sum.cpp

```cpp
class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        for(int i=0;i<nums.size();i++)
        {
          for(int j=i+1;j<nums.size();j++)
          {
            if(nums[i]+nums[j]==target)
            {
              return {i,j};
            }
          }
        }
        return {};
    }
};
```

## My notes
