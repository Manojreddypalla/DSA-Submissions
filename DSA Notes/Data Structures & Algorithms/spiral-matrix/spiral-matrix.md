<!-- dsa-vault e781e5a5792427bf9bafa079a1ad1b1923819735b161b7b1dba87b9e56bcdee1 -->
# Spiral Matrix

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/spiral-matrix`

## Submissions

### submission-3.cpp

```cpp
class Solution {
public:
    vector<int> spiralOrder(vector<vector<int>>& matrix) {
        vector<int> ans;
        int top=0;
        int bottom=matrix.size()-1;
        int left=0;
        int right=matrix[0].size()-1;

        while(left<=right && top <= bottom)
        {
            // left to right
            for(int i=left;i<=right;i++)
            {
                ans.push_back(matrix[top][i]);
            }
            top++;
            for(int i=top;i<=bottom;i++)
            {
                ans.push_back(matrix[i][right]);
            }
            right--;
            // bottom right to left 
            if(top<=bottom)
            {
                for(int i=right;i>=left;i--)
                {
                    ans.push_back(matrix[bottom][i]);
                }
                bottom--;
            }
            // bottom to up
            if(left<=right)
            {for(int i=bottom;i>=top;i--)
            {
                ans.push_back(matrix[i][left]);
            }
            left ++;

            }
        }
        return ans;
        
    }
};
```
