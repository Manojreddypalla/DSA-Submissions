<!-- dsa-vault b8c2c9b7741bf5b837beff386dc3380ddc1f1081a72f759be35016c46b1455d6 -->
# Max Area Of Island

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/max-area-of-island`

## Submissions

### submission-7.cpp

```cpp
class Solution {
public:
    
    int areafinder(vector<vector<int>>& grid,int i,int j)
    {
        int row,col;
        row=grid.size();
        col=grid[0].size();
        if(i<0||i>=row||j<0||j>=col)
        {
            return 0;
        }
        if(grid[i][j]!=1)
        {
            return 0;
        }
        grid[i][j]=2;
        int area=1;

        area+=areafinder(grid,i+1,j);
        area+=areafinder(grid,i-1,j);
        area+=areafinder(grid,i,j+1);
        area+=areafinder(grid,i,j-1);

        return area;


    }


    int maxAreaOfIsland(vector<vector<int>>& grid) {
        
        int i,j,row,col,maxarea=0;
        row=grid.size();
        col=grid[0].size();
        for(i=0;i<row;i++)
        {
            for(j=0;j<col;j++)
            {
                if(grid[i][j]==1)
                {
                    int area =areafinder(grid,i,j);
                    maxarea=max(maxarea,area);

                }
            }
        }
        return maxarea;
    }
};
```
