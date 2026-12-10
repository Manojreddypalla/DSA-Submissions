<!-- dsa-vault 3fa93bbf306596a3efada5267631ad272a9bc6b79d7203870dc0fd45fd52f863 -->
# 53 Maximum Subarray

[Course home](../../Start%20Here.md) · [leet code](../_Index.md)

Repository folder: `leet code/53-maximum-subarray`

## Problem statement

**[Maximum Subarray](https://leetcode.com/problems/maximum-subarray)**

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)

---

Given an integer array `nums`, find the subarray with the largest sum, and return *its sum*.

**Example 1:**

```
Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6
Explanation: The subarray [4,-1,2,1] has the largest sum 6.
```

**Example 2:**

```
Input: nums = [1]
Output: 1
Explanation: The subarray [1] has the largest sum 1.
```

**Example 3:**

```
Input: nums = [5,4,-1,7,8]
Output: 23
Explanation: The subarray [5,4,-1,7,8] has the largest sum 23.
```

**Constraints:**

* `1 <= nums.length <= 10⁵`
* `-10⁴ <= nums[i] <= 10⁴`

**Follow up:** If you have figured out the `O(n)` solution, try coding another solution using the **divide and conquer** approach, which is more subtle.

## Submissions

### maximum-subarray.cpp

```cpp
class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        int res = nums[0];
        int total = 0;

        for (int n : nums) {
            if (total < 0) {
                total = 0;
            }

            total += n;
            res = max(res, total);
        }

        return res;        
    }
};
```
