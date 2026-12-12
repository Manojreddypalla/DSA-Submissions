# Build Array from Permutation

## Question

Produce an array in which position i contains the value at index nums[i] in the original permutation.

[Original question](https://leetcode.com/problems/build-array-from-permutation)

[Statement saved with the submission](../../../../C%2B%2B/Easy/1920-build-array-from-permutation/README.md)

## Solution

Look up nums[nums[i]] for each output position. The permutation guarantees that every lookup index falls in range.

## Complexity

O(n) time, O(n) output space.

## Submitted code

### 1920-build-array-from-permutation.cpp

```cpp
class Solution {
public:
    vector<int> buildArray(vector<int>& nums) {
        vector<int> ans(nums.size());
        for(int i=0;i<nums.size();i++)
        {
            ans[i]=nums[nums[i]];

        }
        return ans;
    }
};
```

## My notes
