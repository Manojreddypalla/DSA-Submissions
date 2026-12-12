# Trapping Rain Water

## Question

Compute the volume held between bars after raining.

[Original question](https://neetcode.io/problems/trapping-rain-water/question)

## Solution

For each index, rescan both sides to find their highest bars. The lower of those walls determines the local water level, from which the current bar height is subtracted.

## Complexity

O(n²) time, O(1) auxiliary space for the submitted scans.

## Submitted code

### submission-0.cpp

```cpp
class Solution {
public:
    int trap(vector<int>& height) {
        if(height.empty())
        {
            return 0;
        }
        int n=height.size();
        int res=0;
        for(int i=0;i<n;i++)
        {
            int left=height[i];
            int right=height[i];
            for(int j=0;j<i;j++)
            {
                left=max(left,height[j]);
            }
            for(int j=i+1;j<n;j++)
            {
                right=max(right,height[j]);
            }
            res+=min(left,right)-height[i];

        }
        return res;

    }
};
```

### submission-1.cpp

```cpp
class Solution {
public:
    int trap(vector<int>& height) {
        if(height.empty())
        {
            return 0;
        }
        int n=height.size();
        int res=0;
        for(int i=0;i<n;i++)
        {
            int left=height[i];
            int right=height[i];
            for(int j=0;j<i;j++)
            {
                left=max(left,height[j]);
            }
            for(int j=i+1;j<n;j++)
            {
                right=max(right,height[j]);
            }
            res+=min(left,right)-height[i];

        }
        return res;

    }
};
```

## My notes
