# Sort Colors

## Question

Group the values 0, 1, and 2 in ascending order in place.

[Original question](https://neetcode.io/problems/sort-colors/question)

## Solution

The submission calls std::sort and obtains the ordering. For the exercise variant that disallows library sorting, use three regions or count the three values.

## Complexity

O(n log n) comparisons for the submitted library sort.

## Submitted code

### submission-0.cpp

```cpp
#include<algorithm>
class Solution {
public:
    void sortColors(vector<int>& nums) {
        return sort(nums.begin(),nums.end());
    }
};
```

## My notes
