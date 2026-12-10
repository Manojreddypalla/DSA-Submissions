<!-- dsa-vault 65db946773b75b98f50bd90f548fe68bc25cfaf2bc50e4cf28a58aab32ce9440 -->
# 0179 Largest Number

[Course home](../../../Start%20Here.md) · [Medium](../_Index.md)

Repository folder: `C++/Medium/0179-largest-number`

## Problem statement

**[179. Largest Number](https://leetcode.com/problems/largest-number)**

**Medium**

---

Given a list of non-negative integers `nums`, arrange them such that they form the largest number and return it.

Since the result may be very large, so you need to return a string instead of an integer.

**Example 1:**

```
Input: nums = [10,2]
Output: "210"
```

**Example 2:**

```
Input: nums = [3,30,34,5,9]
Output: "9534330"
```

**Constraints:**

* `1 <= nums.length <= 100`
* `0 <= nums[i] <= 10⁹`

## Submissions

### 0179-largest-number.cpp

```cpp
class Solution {
public:

     static bool cmp(string a,string b)
    {
        return a+b>b+a;
    }
    string largestNumber(vector<int>& nums) 
    {
       vector<string> arr;
       for(int num:nums)
       {
        arr.push_back(to_string(num));

       }

       sort(arr.begin(),arr.end(),cmp);

       if(arr[0]=="0")
       {
        return "0";
       }
       string ans ="";
       for(auto mm:arr)
       {
        ans+=mm;


       }
       return ans;
       
    }
};
```
