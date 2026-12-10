<!-- dsa-vault 8861dcd0c9911ac11a2b6fbebb6a878fb477e7eb84cc0e4cccab8acf217619b2 -->
# Single Number

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/single-number`

## Submissions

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
