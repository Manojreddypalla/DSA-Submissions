<!-- dsa-vault e2648d790c45f3abfa3d7b1bfe382e3d01969b9e86f8cdf7d0ca191f214a204f -->
# 0001 Two Sum

[Course home](../../Start%20Here.md) · [leet code](../_Index.md)

Repository folder: `leet code/0001-two-sum`

## Problem statement

**[1. Two Sum](https://leetcode.com/problems/two-sum)**

**Easy**

---

Given an array of integers `nums` and an integer `target`, return *indices of the two numbers such that they add up to `target`*.

You may assume that each input would have ***exactly* one solution**, and you may not use the *same* element twice.

You can return the answer in any order.

**Example 1:**

```
Input: nums = [2,7,11,15], target = 9
Output: [0,1]
Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].
```

**Example 2:**

```
Input: nums = [3,2,4], target = 6
Output: [1,2]
```

**Example 3:**

```
Input: nums = [3,3], target = 6
Output: [0,1]
```

**Constraints:**

* `2 <= nums.length <= 10⁴`
* `-10⁹ <= nums[i] <= 10⁹`
* `-10⁹ <= target <= 10⁹`
* **Only one valid answer exists.**

**Follow-up:**Can you come up with an algorithm that is less than `O(n²)` time complexity?

## Submissions

### 0001-two-sum.cpp

```cpp
class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        for(int i=0;i<nums.size();i++)
        {
          for(int j=i+1;j<nums.size();j++)
          {
            if(nums[i]+nums[j]==target)
            {
              return {i,j};
            }
          }
        }
        return {};
    }
};
```
