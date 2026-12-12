# Longest Common Subsequence

## Question

Find the maximum length of a sequence that appears in both strings in order, allowing gaps.

[Original question](https://neetcode.io/problems/longest-common-subsequence/question)

## Solution

Memoize pairs of suffix start indices. Equal leading characters contribute one and advance both indices; otherwise take the best of skipping one character from either string.

## Complexity

O(mn) active states and time. The submission allocates a fixed 1001 × 1001 table and uses O(m+n) recursion depth.

## Submitted code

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

## My notes
