<!-- dsa-vault ff6e35a99e1be4fcabaf69b5876660e8fb6af361c21dae841bbe2fda1b057998 -->
# Find First And Last Position Of Element In Sorted Array

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/find-first-and-last-position-of-element-in-sorted-array`

## Submissions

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
