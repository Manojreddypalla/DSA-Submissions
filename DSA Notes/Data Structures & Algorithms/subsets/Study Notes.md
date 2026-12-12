# Subsets

## Question

Return the power set of a list of distinct values.

[Original question](https://neetcode.io/problems/subsets/question)

## Solution

Record the current path at each recursion node. Continue only at later indices, so each subset is generated once and the initial empty path is included.

## Complexity

O(n × 2ⁿ) time including copies, O(n) auxiliary space beyond output.

## Submitted code

### submission-0.cpp

```cpp
class Solution {
public:
    vector<vector<int>> ans;
    void solve(int n,vector<int>&nums,vector<int>&temp)
    {
        ans.push_back(temp);
        for(int i=n;i<nums.size();i++)
        {
            temp.push_back(nums[i]);
            solve(i+1,nums,temp);
            temp.pop_back();
        }
    }
    vector<vector<int>> subsets(vector<int>& nums) {
        vector<int> temp;
        solve(0,nums,temp);
        return ans;
    }
};
```

### submission-1.cpp

```cpp
class Solution {
public:
    vector<vector<int>> ans;
    void solve(int n,vector<int>&nums,vector<int>&temp)
    {
        ans.push_back(temp);
        for(int i=n;i<nums.size();i++)
        {
            temp.push_back(nums[i]);
            solve(i+1,nums,temp);
            temp.pop_back();
        }
    }
    vector<vector<int>> subsets(vector<int>& nums) {
        vector<int> temp;
        solve(0,nums,temp);
        return ans;
    }
};
```

### submission-4.cpp

```cpp
class Solution {
public:
    vector<vector<int>> ans;
    void solve(int n,vector<int>&nums,vector<int>&temp)
    {
        ans.push_back(temp);
        for(int i=n;i<nums.size();i++)
        {
            temp.push_back(nums[i]);
            solve(i+1,nums,temp);
            temp.pop_back();
            
        }
        

    }
    vector<vector<int>> subsets(vector<int>& nums) {
        vector<int>temp;
        solve(0,nums,temp);
        return ans;
    }
};
```

## My notes
