# Combination Sum

## Question

List combinations of reusable positive candidates that add up to the target.

[Original question](https://neetcode.io/problems/combination-target-sum/question)

## Solution

Backtrack while reducing the remaining sum. Recurse from the chosen index to permit reuse and prevent reordered duplicates. A zero remainder records the path; negative terminates it.

## Complexity

Time is proportional to explored branches and copies of answers. Stack and path depth are at most target divided by the smallest candidate.

## Submitted code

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

## My notes
