<!-- dsa-vault fc290e2ee9d0391d22655cdaaccde7163da518f0a85f90fe2da4cb449559e09e -->
# 3300 Minimum Element After Replacement With Digit Sum

[Course home](../../Start%20Here.md) · [leet code](../_Index.md)

Repository folder: `leet code/3300-minimum-element-after-replacement-with-digit-sum`

## Problem statement

**[3300. Minimum Element After Replacement With Digit Sum](https://leetcode.com/problems/minimum-element-after-replacement-with-digit-sum)**

**Easy**

---

You are given an integer array `nums`.

You replace each element in `nums` with the **sum** of its digits.

Return the **minimum** element in `nums` after all replacements.

**Example 1:**

**Input:** nums = [10,12,13,14]

**Output:** 1

**Explanation:**

`nums` becomes `[1, 3, 4, 5]` after all replacements, with minimum element 1.

**Example 2:**

**Input:** nums = [1,2,3,4]

**Output:** 1

**Explanation:**

`nums` becomes `[1, 2, 3, 4]` after all replacements, with minimum element 1.

**Example 3:**

**Input:** nums = [999,19,199]

**Output:** 10

**Explanation:**

`nums` becomes `[27, 10, 19]` after all replacements, with minimum element 10.

**Constraints:**

* `1 <= nums.length <= 100`
* `1 <= nums[i] <= 10⁴`

## Submissions

### 3300-minimum-element-after-replacement-with-digit-sum.cpp

```cpp
class Solution {
public:
    int minElement(vector<int>& nums) {
        int ans = 37;
        for (int num : nums) {
            int dig = 0;
            while (num) {
                dig += num % 10;
                num /= 10;
            }
            ans = min(ans, dig);
        }
        return ans;
    }
};
```
