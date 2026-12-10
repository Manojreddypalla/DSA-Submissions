<!-- dsa-vault c0ddd9826433c1e3489ea132796dbff8690ec8f95f6b020bb9ea4d419bab06e8 -->
# Longest Common Subsequence

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/longest-common-subsequence`

## Submissions

### submission-13.cpp

```cpp
#include <bits/stdc++.h>
class Solution {
public:
int dp[1001][1001];

    int solve(int i,int j,string &a , string &b)
    {
        if(i==a.size()||j==b.size())
        {
            return 0;
        }
        if(dp[i][j]!=-1)
        {
            return dp[i][j];
        }

        if(a[i]==b[j])
        {
            return dp[i][j]=1+solve(i+1,j+1,a,b);
        }
        return dp[i][j]=max(solve(i,j+1,a,b),solve(i+1,j,a,b));
    }

 
    int longestCommonSubsequence(string text1, string text2) {
       
        memset(dp,-1,sizeof(dp));
         return solve(0,0,text1,text2);
        
    }
};
```

### submission-15.cpp

```cpp
#include <bits/stdc++.h>
class Solution {
public:
int dp[1001][1001];

    int solve(int i,int j,string &a , string &b)
    {
        if(i==a.size()||j==b.size())
        {
            return 0;
        }
        if(dp[i][j]!=-1)
        {
            return dp[i][j];
        }

        if(a[i]==b[j])
        {
            return dp[i][j]=1+solve(i+1,j+1,a,b);
        }
        dp[i][j]=max(solve(i,j+1,a,b),solve(i+1,j,a,b));
    
    return dp[i][j];}

 
    int longestCommonSubsequence(string text1, string text2) {
       
        memset(dp,-1,sizeof(dp));
         return solve(0,0,text1,text2);
        
    }
};
```
