# Find First and Last Position of Element in Sorted Array

## Question

Return the first and last indices of a target in sorted input, or two -1 values.

[Original question](https://neetcode.io/problems/find-first-and-last-position-of-element-in-sorted-array/question)

## Solution

Use lower_bound to find the first value at least the target, then verify equality. Use upper_bound minus one for the last equal position.

## Complexity

O(log n) time, O(1) auxiliary space.

## Submitted code

### submission-2.cpp

```cpp
class Solution {
public:
    vector<int> searchRange(vector<int>& nums, int target) {

        auto lb = lower_bound(nums.begin(), nums.end(), target);

        if (lb == nums.end() || *lb != target)
            return {-1, -1};

        auto ub = upper_bound(nums.begin(), nums.end(), target);

        return {
            (int)(lb - nums.begin()),
            (int)(ub - nums.begin() - 1)
        };
    }
};
```

## My notes
