<!-- dsa-vault f5cbc352b6aa2db5e6dc9a1bcf4a385440ea2b2803f2505af0cf774c5d7e999b -->
# Find Minimum In Rotated Sorted Array

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/find-minimum-in-rotated-sorted-array`

## Submissions

### submission-1.cpp

```cpp
class Solution {
public:
    int findMin(vector<int> &nums) {
        int l=0;
        int r=nums.size()-1;

        while(l<r)
        {
            int mid=l+(r-l)/2;
            if(nums[mid]>nums[r])
            {
                l=mid+1;
            }
            else{
                r=mid;;
            }
        }
        return nums[l];
        
    }
};
```

### submission-2.cpp

```cpp
class Solution {
public:
    int findMin(vector<int> &nums) {
        int l=0;
        int r=nums.size()-1;

        while(l<r)
        {
            int mid=l+(r-l)/2;
            if(nums[mid]>nums[r])
            {
                l=mid+1;
            }
            else{
                r=mid;;
            }
        }
        return nums[l];
        
    }
};
```

### submission-3.cpp

```cpp
class Solution {
public:
    int findMin(vector<int> &nums) {
        return *min_element(nums.begin(), nums.end());
    }
};
```
