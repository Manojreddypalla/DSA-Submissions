<!-- dsa-vault 7f048c6e921c04b8de7eebdde1d823fefd4a0341432b324c257f7b5ebda589b6 -->
# Subsets

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/subsets`

## Submissions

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
