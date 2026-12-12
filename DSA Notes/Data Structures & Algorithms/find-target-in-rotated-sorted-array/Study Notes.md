# Search in Rotated Sorted Array

## Question

Find the target index in a rotated sorted array of distinct values or return -1.

[Original question](https://neetcode.io/problems/find-target-in-rotated-sorted-array/question)

## Solution

At least one half remains sorted. Check whether the target lies inside that half's value bounds before discarding a range.

## Complexity

O(log n) time, O(1) auxiliary space.

## Submitted code

### submission-2.cpp

```cpp
class Solution {
public:
    int search(vector<int>& nums, int target) {
        int left=0;
        int right=nums.size()-1;
        while(left<=right)
        {
            int mid=left+(right-left)/2;
            if(nums[mid]==target)
            {
                return mid;
            }
            if(nums[left]<=nums[mid])
            {
                if(nums[left]<=target && target < nums[mid])
                {
                    right=mid-1;
                }
                else{
                    left=mid+1;
                }
            }

            else
            {
                if(nums[mid]<target && target<=nums[right])
                {
                    left=mid+1;
                }
                else{
                    right=mid-1;
                }
            }
          
         




        }
         return -1;
    }
};
```

## My notes
