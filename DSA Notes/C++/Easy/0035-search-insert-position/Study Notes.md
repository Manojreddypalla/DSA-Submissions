# Search Insert Position

## Question

Find the index of a target in sorted input or the index at which to insert it.

[Original question](https://leetcode.com/problems/search-insert-position)

[Statement saved with the submission](../../../../C%2B%2B/Easy/0035-search-insert-position/README.md)

## Solution

lower_bound finds the first element greater than or equal to the target. Subtracting the starting iterator gives the index, including n when insertion belongs at the end.

## Complexity

O(log n) time, O(1) auxiliary space.

## Submitted code

### 0035-search-insert-position.cpp

```cpp
#include<algorithm>
class Solution {
public:
    int searchInsert(vector<int>& nums, int target) {
        return lower_bound(nums.begin(),nums.end(),target)-nums.begin();
        
    }
};
```

## My notes
