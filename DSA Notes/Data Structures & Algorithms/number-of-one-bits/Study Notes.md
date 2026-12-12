# Number of 1 Bits

## Question

Count the set bits of an unsigned integer.

[Original question](https://neetcode.io/problems/number-of-one-bits/question)

## Solution

Add the lowest bit to the count, shift right, and repeat until no bits remain.

## Complexity

O(w) time and O(1) space, with at most 32 iterations here.

## Submitted code

### submission-2.cpp

```cpp
class Solution {
public:
    int hammingWeight(uint32_t n) {
        int c=0;
        while(n)
        {
            if(n&1)
            {
                c++;
            }
            n=n>>1;
        }
        return c;

    }
};
```

## My notes
