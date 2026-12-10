<!-- dsa-vault 08343c0f6a429eeceb60f677c01fa9316815fbcc81983d1447b9313da29e73d3 -->
# Jump Game

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/jump-game`

## Submissions

### submission-3.cpp

```cpp
class Solution {
public:
    bool canJump(vector<int>& nums) {
        int n=nums.size();
        int current=0;
        int next=0;


        for(int i=0;i<n;i++)
        {
            if(i>next)
            {
                return false;
            }
            current=i+nums[i];
            next =max(next,current);

        }
    return true;
        
        
    }
};
```
