# Contains Duplicate

## Question

Check whether some number occurs at least twice.

[Original question](https://leetcode.com/problems/contains-duplicate)

[Statement saved with the submission](../../../leet%20code/0217-contains-duplicate/README.md)

## Solution

Set membership captures uniqueness. The Python attempt compares the distinct count to input length, so an empty array is correctly duplicate-free.

## Complexity

Expected O(n) time and O(n) auxiliary space for the set approach.

## Submitted code

### 0217-contains-duplicate.cpp

```cpp
class Solution {
public:
    bool containsDuplicate(vector<int>& nums) {
        unordered_set<int> s(nums.begin(),nums.end());
        if(nums.size()!=s.size())
        {
            return true;
        }
        else{
            return false;
        }
    }
};
```

### 0217-contains-duplicate.py

```python
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        if len(set(nums))==len(nums):
            return False
        else :
            return True   
```

## My notes
