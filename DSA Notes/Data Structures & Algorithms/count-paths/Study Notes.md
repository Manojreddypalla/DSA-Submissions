# Unique Paths

## Question

Count paths across an empty rectangular grid using only right or down moves.

[Original question](https://neetcode.io/problems/count-paths/question)

## Solution

The one-row DP starts with ones. When updating a cell, its old value represents the route count from above, while the already updated left cell represents routes from the left.

## Complexity

O(rows × columns) time, O(columns) auxiliary space.

## Submitted code

### submission-2.cpp

```cpp
class Solution {
public:
    
    int solve(int m,int n,map<pair<int,int>,int>& me)
    {
        if(me.count({m,n}))
        {
            return me[{m,n}];
        }
        if(m==1&&n==1)
        {
            return 1;
        }
        if(m==0||n==0)
        {
            return 0;
        }
       return me[{m,n}]=solve(m-1,n,me)+solve(m,n-1,me);
    }




    int uniquePaths(int m, int n) {
        map<pair<int,int>,int>ma;
        return solve(m,n,ma);

        
    }
};
```

### submission-3.cpp

```cpp
class Solution {
public:
    int uniquePaths(int m, int n) {
        
        vector<vector<int>> dp(m, vector<int>(n, 1));

        for (int r = 1; r < m; r++) {
            for (int c = 1; c < n; c++) {
                
                dp[r][c] =
                    dp[r - 1][c] +
                    dp[r][c - 1];
            }
        }

        return dp[m - 1][n - 1];
    }
};
```

### submission-5.cpp

```cpp
class Solution {
public:
    int uniquePaths(int m, int n) {
        vector <int> dp(n,1);
        for(int r=1;r<m;r++)
        {
            for(int c=1;c<n;c++)
            {
                dp[c]=dp[c]+dp[c-1];

            }

        }
        return dp[n-1];
    }
};
```

## My notes
