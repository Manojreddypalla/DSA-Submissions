# Search a 2D Matrix

## Question

Determine whether a value occurs in a matrix whose rows are sorted and whose row ranges are ordered.

[Original question](https://neetcode.io/problems/search-2d-matrix/question)

## Solution

The submissions scan every cell. The range-based attempt also copies each row. A flattened-index binary search can use the ordering guaranteed by the question.

## Complexity

O(rows × columns) time. The row-copy attempt uses O(columns) extra space.

## Submitted code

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

## My notes
