# Jump Game

## Question

Decide whether the final index is reachable when each value sets its maximum jump length.

[Original question](https://neetcode.io/problems/jump-game/question)

## Solution

Track the farthest position reachable from positions already scanned. An index beyond that boundary cannot be reached, so scanning can stop.

## Complexity

O(n) time, O(1) auxiliary space.

## Submitted code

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

## My notes
