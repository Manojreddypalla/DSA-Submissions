# Intersection of Two Arrays

## Question

Return each value present in both arrays exactly once.

[Original question](https://neetcode.io/problems/intersection-of-two-arrays/question)

## Solution

Build ordered sets to remove duplicates. The standard set_intersection advances through both sorted sets and emits their shared values.

## Complexity

O(n log(n+1) + m log(m+1)) time, O(n+m) auxiliary space.

## Submitted code

### submission-1.cpp

```cpp
#include<algorithm>
class Solution {
public:
    vector<int> intersection(vector<int>& nums1, vector<int>& nums2) {
        set<int> s1(nums1.begin(),nums1.end()),s2(nums2.begin(),nums2.end());
        vector<int> ans;
        set_intersection(
            s1.begin(),s1.end(),s2.begin(),s2.end(),back_inserter(ans)
        );
        return ans;
        

    }
};
```

## My notes
