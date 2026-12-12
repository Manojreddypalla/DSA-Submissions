# Spiral Matrix

## Question

Return matrix entries in clockwise spiral order.

[Original question](https://neetcode.io/problems/spiral-matrix/question)

## Solution

The code walks the top, right, bottom, and left edges while tightening each boundary. Recheck remaining rows and columns before the final two sweeps to avoid repeats on thin layers.

## Complexity

O(rows × columns) time, O(1) auxiliary space beyond output.

## Submitted code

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

## My notes
