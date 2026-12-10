<!-- dsa-vault 84f8feafbd66eace7cbdaacd9f67f3145e0e3d46f008c163756b09185320de39 -->
# Combination Target Sum

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/combination-target-sum`

## Submissions

### submission-3.cpp

```cpp
class Solution {
public:
    vector<vector<int>> ans;
    void solve(int start,int target,vector<int>& nums,vector<int>& temp)
    {
        if (target ==0)
        {
            ans.push_back(temp);
            return;
        }
        if(target<0)
        {
            return;
        }
        for(int i=start;i<nums.size();i++)
        {
            temp.push_back(nums[i]);
            solve(i,target-nums[i],nums,temp);
            temp.pop_back();
        }

    }







    vector<vector<int>> combinationSum(vector<int>& nums, int target) {
        vector<int> temp;
        solve(0,target,nums,temp);
        return ans;
    }
};
```

### submission-4.cpp

```cpp
class Solution {
public:
    vector<vector<int>>ans;
    void solve(int j,vector<int>&temp,vector<int>&nums,int target)
    {
        if(target==0)
        {
            ans.push_back(temp);

        }
        if(target<0)
        {
            return ;

        }
        for(int i=j;i<nums.size();i++)
        {
            temp.push_back(nums[i]);
            solve(i,temp,nums,target-nums[i]);
            temp.pop_back();

        }
        
    }
    
    vector<vector<int>> combinationSum(vector<int>& nums, int target) {
        vector<int> temp;
        solve(0,temp,nums,target);
        return ans;
        
    }
};
```
