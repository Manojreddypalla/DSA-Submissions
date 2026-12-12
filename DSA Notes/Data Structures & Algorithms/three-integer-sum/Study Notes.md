# 3Sum

## Question

Return the unique value triplets formed from distinct positions whose sum is zero.

[Original question](https://neetcode.io/problems/three-integer-sum/question)

## Solution

Submission 5 sorts the input, enumerates index triples, and uses a set of sorted triplets to remove duplicates. Fixing the first value and using two pointers can eliminate one loop.

## Complexity

The baseline enumerates O(n³) triples, plus logarithmic set work for matching triples.

## Submitted code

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

## My notes
