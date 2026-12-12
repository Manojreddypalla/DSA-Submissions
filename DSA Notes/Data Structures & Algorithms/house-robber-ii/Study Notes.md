# House Robber II

## Question

Solve the same nonadjacent selection problem when the first and last houses are neighbors.

[Original question](https://neetcode.io/problems/house-robber-ii/question)

## Solution

The code runs linear robber DP on two ranges, one excluding each endpoint. Every valid selection belongs to at least one of these ranges. Handle a single house directly.

## Complexity

O(n) time and O(n) auxiliary space.

## Submitted code

### submission-4.cpp

```cpp


class Solution {
public:
    int solve(int n,vector<int>&nums,vector<int> & dp)
    {
        if(n==0)
        {
            return nums[0];
        }
        if(n<0)
        {
            return 0;
        }
        if(dp[n]!=-1)
        {
            return dp[n];
        }

        int take=nums[n]+solve(n-2,nums,dp);
        int nottake=solve(n-1,nums,dp);
        return dp[n]=max(take,nottake);

    }
    int rob(vector<int>& nums) {
        int n=nums.size();
        if(n==1)
        {
            return nums[0];
        }
        vector<int> t1(nums.begin(),nums.end()-1);
        vector<int>t2(nums.begin()+1,nums.end());
        vector<int> dp1(t1.size(),-1);
        vector<int>dp2(t2.size(),-1);

        int ans1=solve(t1.size()-1,t1,dp1);
        int ans2=solve(t2.size()-1,t2,dp2);

        return max(ans1,ans2);
        
       
    }
};
```

### submission-13.cpp

```cpp
class Solution {
public:
    int solve(int n,vector<int>&nums,vector<int>&dp)
    {
        if(n==0)
        {
            return nums[0];
        }
        if(n<0)
        {
            return 0;
        }

        if(dp[n]!=-1)
        {
            return dp[n];
        }
        int run1=nums[n]+solve(n-2,nums,dp);
        int run2=solve(n-1,nums,dp);
        return dp[n]=max(run1,run2);
    }
    int rob(vector<int>& nums) {
       int n=nums.size();
        if(n==1)
        {
            return nums[0];
        }
        
        vector<int>run1(nums.begin(),nums.end()-1);
        vector<int>run2(nums.begin()+1,nums.end());
        //we are gonna do 2 dp tooo hhere 
        vector<int>dp1(run1.size(),-1);
        vector<int>dp2(run2.size(),-1);

        int rob1=solve(run1.size()-1,run1,dp1);
        int rob2=solve(run2.size()-1,run2,dp2);
        return max(rob1,rob2);
        
    }
};
```

### submission-14.cpp

```cpp
class Solution {
public:
    int solve(int n,vector<int>&nums,vector<int>&dp)
    {
        if(n==0)
        {
            return nums[0];
        }
        if(n<0)
        {
            return 0;
        }

        if(dp[n]!=-1)
        {
            return dp[n];
        }
        int run1=nums[n]+solve(n-2,nums,dp);// we are doing it in backward direction
        int run2=solve(n-1,nums,dp);
        return dp[n]=max(run1,run2);
    }
    int rob(vector<int>& nums) {
       int n=nums.size();
        if(n==1)
        {
            return nums[0];
        }
        
        vector<int>run1(nums.begin(),nums.end()-1);
        vector<int>run2(nums.begin()+1,nums.end());
        //we are gonna do 2 dp tooo hhere 
        vector<int>dp1(run1.size(),-1);
        vector<int>dp2(run2.size(),-1);

        int rob1=solve(run1.size()-1,run1,dp1); 
        //-1 as size is not same number as last index as index starts from 0 to n-1 even so we have n elements wow 
        int rob2=solve(run2.size()-1,run2,dp2);
        return max(rob1,rob2);
        
    }
};
```

## My notes
