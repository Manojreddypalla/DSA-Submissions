# Next Permutation

## Question

Replace the sequence with its immediate lexicographic successor, wrapping to the smallest ordering at the end.

[Original question](https://neetcode.io/problems/next-permutation/question)

## Solution

The submission delegates to std::next_permutation. Its usual steps are finding the rightmost ascent, swapping its left value with the rightmost greater value, then reversing the suffix.

## Complexity

O(n) time and O(1) auxiliary space.

## Submitted code

### submission-0.cpp

```cpp
class Solution {
public:
    void nextPermutation(vector<int>& nums) {
        next_permutation(nums.begin(),nums.end());
    }
};
```

## My notes
