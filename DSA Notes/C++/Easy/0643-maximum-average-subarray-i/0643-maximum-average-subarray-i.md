<!-- dsa-vault ef4d0e754448f663fb405085634247f919bfe6d341d716188186f9e8da404744 -->
# 0643 Maximum Average Subarray I

[Course home](../../../Start%20Here.md) · [Easy](../_Index.md)

Repository folder: `C++/Easy/0643-maximum-average-subarray-i`

## Problem statement

**[643. Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i)**

**Easy**

---

You are given an integer array `nums` consisting of `n` elements, and an integer `k`.

Find a contiguous subarray whose **length is equal to** `k` that has the maximum average value and return *this value*. Any answer with a calculation error less than `10⁻⁵` will be accepted.

**Example 1:**

```
Input: nums = [1,12,-5,-6,50,3], k = 4
Output: 12.75000
Explanation: Maximum average is (12 - 5 - 6 + 50) / 4 = 51 / 4 = 12.75
```

**Example 2:**

```
Input: nums = [5], k = 1
Output: 5.00000
```

**Constraints:**

* `n == nums.length`
* `1 <= k <= n <= 10⁵`
* `-10⁴ <= nums[i] <= 10⁴`

## Submissions

### 0643-maximum-average-subarray-i.cpp

```cpp
class Solution {
public:
    double findMaxAverage(vector<int>& nums, int k) {
        int sum=0;
        for(int i=0;i<k;i++)
        {
            sum+=nums[i];

        }
        int msum=sum;
        for(int i=k;i<nums.size();i++)
        {
            sum+=nums[i];
            sum-=nums[i-k];
            msum=max(msum,sum);
        }
        return double(msum)/k;
    }
};
```
