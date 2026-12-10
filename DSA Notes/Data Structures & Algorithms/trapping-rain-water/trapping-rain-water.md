<!-- dsa-vault 3c93f471b14523b81c956e7eed632db2fea3f68635c2d33f38cb74179dac586a -->
# Trapping Rain Water

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/trapping-rain-water`

## Submissions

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
