# Concatenation of Array

## Question

Return the input array followed by another copy of itself.

[Original question](https://neetcode.io/problems/concatenation-of-array/question)

## Solution

Construct the result from the original range, then append each original element in order.

## Complexity

O(n) time, O(n) output space and O(1) extra space beyond the output.

## Submitted code

### submission-1.cpp

```cpp
class Solution {
public:
    vector<int> getConcatenation(vector<int>& nums) {
        vector<int>res(nums.begin(),nums.end());
        for(auto n:nums)
        {
            res.push_back(n);
        }
        return res;
    }
};
```

## My notes
