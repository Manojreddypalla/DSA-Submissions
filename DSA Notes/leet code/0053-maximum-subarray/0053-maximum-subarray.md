<!-- dsa-vault 94dabfe408a225b54c9191800393ffb4857dd5f4266379aae0e0add77a3d5c76 -->
# 0053 Maximum Subarray

[Course home](../../Start%20Here.md) · [leet code](../_Index.md)

Repository folder: `leet code/0053-maximum-subarray`

## Problem statement

**[53. Maximum Subarray](https://leetcode.com/problems/maximum-subarray)**

**Medium**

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

### 0053-maximum-subarray.cpp

```cpp
class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        int maxs;
        int sum;

        for(int i=0;i<nums.size();i++)
        {
            sum=max(nums[i],sum+nums[i]);
            maxs=max(sum,maxs);
        }
        return maxs;


    }
};
```
