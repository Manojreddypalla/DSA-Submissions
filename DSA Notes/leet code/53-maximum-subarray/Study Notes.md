# Maximum Subarray

## Question

Find the maximum sum of a nonempty contiguous subarray.

[Original question](https://leetcode.com/problems/maximum-subarray)

[Statement saved with the submission](../../../leet%20code/53-maximum-subarray/README.md)

## Solution

Discard a negative running prefix before adding the next value. Keep the largest running sum and seed the answer with the first element so that negative-only arrays still work.

## Complexity

O(n) time and O(1) auxiliary space.

## Submitted code

### maximum-subarray.cpp

```cpp
class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        int res = nums[0];
        int total = 0;

        for (int n : nums) {
            if (total < 0) {
                total = 0;
            }

            total += n;
            res = max(res, total);
        }

        return res;        
    }
};
```

## My notes
