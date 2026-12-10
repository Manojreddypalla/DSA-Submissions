<!-- dsa-vault b68bcc79e5d49e34748004225ec9f3477cd40565aed8ee2758f15bad167bcd1d -->
# Find Target In Rotated Sorted Array

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/find-target-in-rotated-sorted-array`

## Submissions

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
