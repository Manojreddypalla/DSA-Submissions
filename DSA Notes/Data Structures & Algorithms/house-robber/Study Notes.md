# House Robber

## Question

Maximize the sum chosen from a row without choosing adjacent houses.

[Original question](https://neetcode.io/problems/house-robber/question)

## Solution

At each index, compare taking its value plus the best two positions back against skipping it. The source comment distinguishes the last index from the array length.

## Complexity

O(n) time and O(n) memo and recursion space.

## Submitted code

### submission-1.cpp

```cpp
class Solution {
public:
    int rob(vector<int>& nums) {
        int n=nums.size();
        vector<int> dp(n);

        dp[0]=nums[0];



        for(int i = 1 ; i < n ; i++)
        {
            int take=nums[i];
        
        if(i>1)
        {
            take+=dp[i-2];
        }

        int notTaken=dp[i-1];
        dp[i]=max(take,notTaken);

        }
        return dp[n-1];
    }
};
```

### submission-2.cpp

```cpp
class Solution {
public:
    int rob(vector<int>& nums) {
        int n=nums.size();
        vector<int> dp(n);

        dp[0]=nums[0];



        for(int i = 1 ; i < n ; i++)
        {
            int take=nums[i];
        
        if(i>1)
        {
            take+=dp[i-2];
        }

        int notTaken=dp[i-1];
        dp[i]=max(take,notTaken);

        }
        return dp[n-1];
    }
};
```

### submission-9.cpp

```cpp
// class Solution {
// public:
//     int rob(vector<int>& nums) {
//         int n=nums.size();
//         vector<int> dp(n);

//         dp[0]=nums[0];



//         for(int i = 1 ; i < n ; i++)
//         {
//             int take=nums[i];
        
//         if(i>1)
//         {
//             take+=dp[i-2];
//         }

//         int notTaken=dp[i-1];
//         dp[i]=max(take,notTaken);

//         }
//         return dp[n-1];
//     }
// };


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
        vector<int> dp(n,-1);
        return solve(n-1,nums,dp);
       
    }
};
```

### submission-10.cpp

```cpp
// class Solution {
// public:
//     int rob(vector<int>& nums) {
//         int n=nums.size();
//         vector<int> dp(n);

//         dp[0]=nums[0];



//         for(int i = 1 ; i < n ; i++)
//         {
//             int take=nums[i];
        
//         if(i>1)
//         {
//             take+=dp[i-2];
//         }

//         int notTaken=dp[i-1];
//         dp[i]=max(take,notTaken);

//         }
//         return dp[n-1];
//     }
// };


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
        vector<int> dp(n,-1);
        return solve(n-1,nums,dp);
       
    }
};
```

### submission-15.cpp

```cpp
class Solution {
public:

    int solve(int n,vector<int> &nums,vector <int>&dp)
    {
        if(n==0){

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

        int round1=nums[n]+solve(n-2,nums,dp);
        int round2=solve(n-1,nums,dp);
        return dp[n]=max(round1,round2);
        

        
        
        
    }
    int rob(vector<int>& nums) {
        int n=nums.size();
        vector<int>dp(n+1,-1);
        return solve(n-1,nums,dp);
    }
};
```

### submission-16.cpp

```cpp
class Solution {
public:

    int solve(int n,vector<int> &nums,vector <int>&dp)
    {
        if(n==0){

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

        int round1=nums[n]+solve(n-2,nums,dp);
        int round2=solve(n-1,nums,dp);
        return dp[n]=max(round1,round2);
        
    }
    int rob(vector<int>& nums) {
        int n=nums.size();
        vector<int>dp(n+1,-1);
        return solve(n-1,nums,dp);
        //-1 as size is not same number as last index as index starts from 0 to n-1 even so we have n elements wow 
    }
};
```

## My notes
