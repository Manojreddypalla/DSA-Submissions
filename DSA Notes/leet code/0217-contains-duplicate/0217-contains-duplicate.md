<!-- dsa-vault a169f98d386d3fb185bf02dd274d3f280920a1a1b35b1e35260e323a7fd3e583 -->
# 0217 Contains Duplicate

[Course home](../../Start%20Here.md) · [leet code](../_Index.md)

Repository folder: `leet code/0217-contains-duplicate`

## Problem statement

**[217. Contains Duplicate](https://leetcode.com/problems/contains-duplicate)**

**Easy**

---

Given an integer array `nums`, return `true` if any value appears **at least twice** in the array, and return `false` if every element is distinct.

**Example 1:**

**Input:** nums = [1,2,3,1]

**Output:** true

**Explanation:**

The element 1 occurs at the indices 0 and 3.

**Example 2:**

**Input:** nums = [1,2,3,4]

**Output:** false

**Explanation:**

All elements are distinct.

**Example 3:**

**Input:** nums = [1,1,1,3,3,4,3,2,4,2]

**Output:** true

**Constraints:**

* `1 <= nums.length <= 10⁵`
* `-10⁹ <= nums[i] <= 10⁹`

## Submissions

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
