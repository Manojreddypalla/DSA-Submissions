<!-- dsa-vault 995a9984e6c6888625011335b885c1cd46f688eb468256df3c12baa4592d7658 -->
# Unique Paths Ii

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/unique-paths-ii`

## Submissions

### submission-9.cpp

```cpp
class Solution {
public:
   
    int solve(int m, int n, vector<vector<int>>& grid,map<pair<int,int>,int>&memo)
    {
        if(m==0 || n==0)
        {
            return 0;
        }
        if(grid[m-1][n-1]==1)
        {
        
            return 0;
        }
        if(m==1 && n==1)
        {
            return 1;
        }
        
        if(memo.count({m,n}))
        {
            return memo[{m,n}];

        }

        memo[{m,n}]=solve(m-1,n,grid,memo)+solve(m,n-1,grid,memo);
        return memo[{m,n}];
    }

    int uniquePathsWithObstacles(vector<vector<int>>& obstacleGrid) {
        int m=obstacleGrid.size();
        int n=obstacleGrid[0].size();
        map<pair<int,int>,int> memo;
        return solve(m,n,obstacleGrid,memo);  
        
    }
};
```
