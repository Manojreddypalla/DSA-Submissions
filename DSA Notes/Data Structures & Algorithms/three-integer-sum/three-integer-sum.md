<!-- dsa-vault dbedd5364d8e28e79576015626b6c93c83b5975ee034aa5aaf4bfb74bdfef6fa -->
# Three Integer Sum

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/three-integer-sum`

## Submissions

### submission-4.cpp

```cpp
class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& nums) {
        set<vector<int>> unique;
        int n = nums.size();
        
        sort(nums.begin(), nums.end()); // ✅ important

        for(int i = 0; i < n; i++)
        {
            for(int j = i + 1; j < n; j++)
            {
                for(int k = j + 1; k < n; k++)
                {
                    if(nums[i] + nums[j] + nums[k] == 0)
                    {
                        unique.insert({nums[i], nums[j], nums[k]});
                    }
                }
            }
        }

        return vector<vector<int>>(unique.begin(), unique.end());
    }
};
```

### submission-5.cpp

```cpp
class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& nums) {
        set<vector<int>> unique;
        int n = nums.size();
        
        sort(nums.begin(), nums.end()); 

        for(int i = 0; i < n; i++)
        {
            for(int j = i + 1; j < n; j++)
            {
                for(int k = j + 1; k < n; k++)
                {
                    if(nums[i] + nums[j] + nums[k] == 0)
                    {
                        unique.insert({nums[i], nums[j], nums[k]});
                    }
                }
            }
        }

        return vector<vector<int>>(unique.begin(), unique.end());
    }
};
```
