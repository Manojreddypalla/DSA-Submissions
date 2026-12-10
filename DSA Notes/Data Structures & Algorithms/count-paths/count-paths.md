<!-- dsa-vault 322e8065db783cacde9a04a98a71b79a2129d62bedda5d09c28ecf03ace4d244 -->
# Count Paths

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/count-paths`

## Submissions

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
