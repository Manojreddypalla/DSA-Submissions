# Find the Duplicate Number

## Question

Return the repeated value in an array with n+1 entries drawn from 1 through n.

[Original question](https://neetcode.io/problems/find-duplicate-integer/question)

## Solution

Submission 4 compares every later entry with the current one and returns the first equal pair. It uses constant space but is quadratic; the value-as-next-index interpretation also permits a cycle-based solution.

## Complexity

O(n²) time, O(1) auxiliary space for the nested-loop attempt.

## Submitted code

### submission-1.cpp

```cpp
class Solution {
public:
    int findDuplicate(vector<int>& nums) {
        
        for(int i=0;i<nums.size();i++)
        {
            for(int j=0;j<nums.size();j++)
            if(i!=j && nums[i]==nums[j]){
                return nums[i];
            }

        }
        return {};
    }
};
```

### submission-3.cpp

```cpp
class Solution {
public:
    int findDuplicate(vector<int>& nums) {
        
        for(int i=0;i<nums.size();i++)
        {
            for(int j=i+1;j<nums.size();j++)
            if(nums[i]==nums[j]){
                return nums[j];
            }

        }
        return {};
    }
};
```

### submission-4.cpp

```cpp
class Solution {
public:
    int findDuplicate(vector<int>& nums) {
        
        for(int i=0;i<nums.size();i++)
        {
            for(int j=i+1;j<nums.size();j++)
            if(i!=j && nums[i]==nums[j]){
                return nums[j];
            }

        }
        return {};
    }
};
```

### submission-5.cpp

```cpp
class Solution {
public:
    int findDuplicate(vector<int>& nums) {
        
        for(int i=0;i<nums.size();i++)
        {
            for(int j=i+1;j<nums.size();j++)
            if(i!=j && nums[i]==nums[j]){
                return nums[j];
            }

        }
        return {};
    }
};
```

## My notes
