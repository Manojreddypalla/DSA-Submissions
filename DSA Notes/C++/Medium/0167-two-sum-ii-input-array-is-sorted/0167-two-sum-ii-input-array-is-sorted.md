<!-- dsa-vault 3dad31f575bd8f0dc737d059bcabdbbc8c45502b159fd4912eb12ebd2dc49bfe -->
# 0167 Two Sum Ii Input Array Is Sorted

[Course home](../../../Start%20Here.md) · [Medium](../_Index.md)

Repository folder: `C++/Medium/0167-two-sum-ii-input-array-is-sorted`

## Problem statement

**[167. Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted)**

**Medium**

---

Given a **1-indexed** array of integers `numbers` that is already ***sorted in non-decreasing order***, find two numbers such that they add up to a specific `target` number. Let these two numbers be `numbers[index₁]` and `numbers[index₂]` where `1 <= index₁ < index₂ <= numbers.length`.

Return *the indices of the two numbers*`index₁` *and* `index₂`*, **each incremented by one,** as an integer array* `[index₁, index₂]` *of length 2.*

The tests are generated such that there is **exactly one solution**. You **may not** use the same element twice.

Your solution must use only constant extra space.

**Example 1:**

```
Input: numbers = [2,7,11,15], target = 9
Output: [1,2]
Explanation: The sum of 2 and 7 is 9. Therefore, index₁ = 1, index₂ = 2. We return [1, 2].
```

**Example 2:**

```
Input: numbers = [2,3,4], target = 6
Output: [1,3]
Explanation: The sum of 2 and 4 is 6. Therefore index₁ = 1, index₂ = 3. We return [1, 3].
```

**Example 3:**

```
Input: numbers = [-1,0], target = -1
Output: [1,2]
Explanation: The sum of -1 and 0 is -1. Therefore index₁ = 1, index₂ = 2. We return [1, 2].
```

**Constraints:**

* `2 <= numbers.length <= 3 * 10⁴`
* `-1000 <= numbers[i] <= 1000`
* `numbers` is sorted in **non-decreasing order**.
* `-1000 <= target <= 1000`
* The tests are generated such that there is **exactly one solution**.

## Submissions

### 0167-two-sum-ii-input-array-is-sorted.cpp

```cpp
class Solution {
public:
    vector<int> twoSum(vector<int>& numbers, int target) {
        int left=0,right=numbers.size()-1;
        while(left<right)
        {
            int sum=numbers[left]+numbers[right];

            if(sum==target)
            {
                return {left+1,right+1};// for index purpose 
            }
            else if(sum>target)
            {
                right--;

            }
            else{
                left ++;
            }
        }
        return {};
    }
};
```
