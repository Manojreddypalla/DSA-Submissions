# Remove Duplicates from Sorted Array

## Question

Compact equal runs to one value in place and return the length of the unique prefix.

[Original question](https://leetcode.com/problems/remove-duplicates-from-sorted-array)

[Statement saved with the submission](../../../../C%2B%2B/Easy/0026-remove-duplicates-from-sorted-array/README.md)

## Solution

Scan with a read index and retain the position of the last unique value. Write only when the incoming value differs from the last retained value.

## Complexity

O(n) time, O(1) auxiliary space.

## Submitted code

### 0026-remove-duplicates-from-sorted-array.cpp

```cpp
class Solution {
public:
    int removeDuplicates(vector<int>& nums) {
       if(nums.empty())
       {
        return 0;
       }
       int write =0;
       for(int read=1;read<nums.size();read++)
       {
        if(nums[read]!=nums[write])
        {
            write++;
            nums[write]=nums[read];
        }
       }
       return write+1;
    
    }
};
```

## My notes
