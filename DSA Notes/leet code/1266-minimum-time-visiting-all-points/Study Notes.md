# Minimum Time Visiting All Points

## Question

Visit points in input order using unit horizontal, vertical, or diagonal moves and minimize total time.

[Original question](https://leetcode.com/problems/minimum-time-visiting-all-points)

[Statement saved with the submission](../../../leet%20code/1266-minimum-time-visiting-all-points/README.md)

## Solution

For each pair, use diagonal moves until one coordinate is aligned, then finish straight. This takes max(abs(dx), abs(dy)), and no sequence can change either coordinate faster than one per move.

## Complexity

O(n) time and O(1) auxiliary space.

## Submitted code

### 1266-minimum-time-visiting-all-points.cpp

```cpp
class Solution {
public:
    int minTimeToVisitAllPoints(vector<vector<int>>& points) {
        int res=0;
        int x1,x2,y1,y2;
        for(int i=1;i<points.size();i++)
        {
            x1=points[i-1][0];
            y1=points[i-1][1];
            x2=points[i][0];
            y2=points[i][1];

            res+=max(abs(x2-x1),abs(y2-y1));
            
        }
        return res;
        
    }
};
```

### 1266-minimum-time-visiting-all-points.py

```python
class Solution:
    def minTimeToVisitAllPoints(self, points: List[List[int]]) -> int:

        res=0
        for i in range(1,len(points)):
            x1,y1 =points[i-1]
            x2,y2=points[i]
            res+=max(abs(x2-x1),abs(y2-y1))

        return res
```

## My notes
