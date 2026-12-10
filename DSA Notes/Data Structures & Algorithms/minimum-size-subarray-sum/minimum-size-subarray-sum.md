<!-- dsa-vault e997627e3255f18365a90ffcabbbe45f06ac0feae8ca1c5faf2fc307848f899d -->
# Minimum Size Subarray Sum

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/minimum-size-subarray-sum`

## Submissions

### submission-0.cpp

```cpp
class Solution {
public:
    int minSubArrayLen(int target, vector<int>& nums) {
        int left=0;
        int sum =0;
        int ans=INT_MAX;
        for(int right=0;right<nums.size();right++)
        {
            sum+=nums[right];
        
        while(sum>=target)
        {
            ans=min(ans,right-left+1);
            sum=sum-nums[left];
            left++;


        }

        }
        if(ans==INT_MAX)
        {
            return 0;
        }
        return ans;
    }
};
```
