<!-- dsa-vault baa5ff0cebda7d48d9f48a6338043b488ba758664ce9ffb8c49df1a20599e248 -->
# House Robber

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/house-robber`

## Submissions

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
