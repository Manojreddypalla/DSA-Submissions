# Missing Number

## Question

Find the one missing integer among 0 through n.

[Original question](https://neetcode.io/problems/missing-number/question)

## Solution

The C++ sort-and-scan attempt identifies the first mismatch between value and index. The Python sum attempt subtracts the observed sum from the expected sum.

## Complexity

C++ sort costs O(n log n) time. Python sum costs O(n) time and O(1) auxiliary space.

## Submitted code

### submission-2.cpp

```cpp
class Solution {
public:
    int missingNumber(vector<int>& nums) {
        int n=nums.size();
        int req=n*(n+1)/2;
        int sum=accumulate(nums.begin(),nums.end(),0);
        return req-sum;
        
    }
};
```

### submission-3.py

```python
class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        return sum(range(len(nums)+1)) -sum(nums)
        
```

### submission-7.cpp

```cpp
class Solution {
public:
    int missingNumber(vector<int>& nums) {
        sort(nums.begin(),nums.end());
        int n=nums.size();
        for(int i=0;i<n;i++)
        {
            if(i!=nums[i])
            return i;
        }
        return n;
    }
};
```

## My notes
