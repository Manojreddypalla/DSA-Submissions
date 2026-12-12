# Single Number

## Question

Find the lone value when every other integer occurs twice.

[Original question](https://neetcode.io/problems/single-number/question)

## Solution

XOR the values together. Equal values cancel in pairs, so only the unpaired value remains.

## Complexity

O(n) time, O(1) auxiliary space.

## Submitted code

### submission-1.cpp

```cpp
class Solution {
public:
    int singleNumber(vector<int>& nums) {
        int sum=0;
        for(auto n:nums)
        {
            sum=sum^n;
        }
        return sum ;
    }
};
```

## My notes
