<!-- dsa-vault f5dbd653c2d9a083db4741f9e1e0d7e20236ca99b4d21b87828894bc6c3dab89 -->
# Number Of One Bits

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/number-of-one-bits`

## Submissions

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
