<!-- dsa-vault 63743f72d6a2fc8f32945780b646bc309746845a81b42764ee88795d8826cdf0 -->
# Intersection Of Two Arrays

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/intersection-of-two-arrays`

## Submissions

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
