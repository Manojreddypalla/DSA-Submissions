<!-- dsa-vault 96dc32dcc937a33084f559bfae9dd686c89292865008639bbc52e6007fb28458 -->
# Missing Number

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/missing-number`

## Submissions

### submission-2.cpp

```cpp
class Solution {
public:
    int missingNumber(vector<int>& nums) {
        int n=nums.size();
        int req=n*(n+1)/2;
        int sum=accumulate(nums.begin(),nums.end(),0);
        return req-sum;
        
    }
};
```

### submission-3.py

```python
class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        return sum(range(len(nums)+1)) -sum(nums)
        
```

### submission-7.cpp

```cpp
class Solution {
public:
    int missingNumber(vector<int>& nums) {
        sort(nums.begin(),nums.end());
        int n=nums.size();
        for(int i=0;i<n;i++)
        {
            if(i!=nums[i])
            return i;
        }
        return n;
    }
};
```
