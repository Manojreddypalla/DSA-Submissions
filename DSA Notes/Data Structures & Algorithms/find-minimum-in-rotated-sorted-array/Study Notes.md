# Find Minimum in Rotated Sorted Array

## Question

Return the smallest element of a rotated sorted array.

[Original question](https://neetcode.io/problems/find-minimum-in-rotated-sorted-array/question)

## Solution

The submitted min_element scan ignores rotation and still returns the minimum. To meet the logarithmic target, compare the midpoint to the right endpoint and keep the half containing the rotation pivot.

## Complexity

O(n) time and O(1) space for the submitted scan.

## Submitted code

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

## My notes
