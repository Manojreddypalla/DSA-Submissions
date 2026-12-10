<!-- dsa-vault f6c69dbe36e212ecdf8bf2caa0c7fbf042977fda91252d1471d8b3e2a09bb146 -->
# Search 2D Matrix

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/search-2d-matrix`

## Submissions

### submission-5.cpp

```cpp
class Solution {
public:
    bool searchMatrix(vector<vector<int>>& matrix, int target) {
        for(int i=0;i<matrix.size();i++)
        {
            for (int j=0;j<matrix[i].size();j++)
            {
                if(matrix[i][j]==target)
                {
                    return true;
                }
                
            }
        }
        return false;
        
    }
};
```

### submission-6.cpp

```cpp
class Solution {
public:
    bool searchMatrix(vector<vector<int>>& matrix, int target) {
        for(auto row:matrix)
        {
            for(auto i:row)
            {
                if(i== target)

                {
                    return true;
                }
            }
        }
        return false;
    }
};
```
