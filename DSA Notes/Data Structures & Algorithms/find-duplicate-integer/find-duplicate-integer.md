<!-- dsa-vault 8d5ab9ae37c3a282a8b3f910ba99e07270ef06c60c09dc361ab8ce31d044961a -->
# Find Duplicate Integer

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/find-duplicate-integer`

## Submissions

### submission-1.cpp

```cpp
class Solution {
public:
    int findDuplicate(vector<int>& nums) {
        
        for(int i=0;i<nums.size();i++)
        {
            for(int j=0;j<nums.size();j++)
            if(i!=j && nums[i]==nums[j]){
                return nums[i];
            }

        }
        return {};
    }
};
```

### submission-3.cpp

```cpp
class Solution {
public:
    int findDuplicate(vector<int>& nums) {
        
        for(int i=0;i<nums.size();i++)
        {
            for(int j=i+1;j<nums.size();j++)
            if(nums[i]==nums[j]){
                return nums[j];
            }

        }
        return {};
    }
};
```

### submission-4.cpp

```cpp
class Solution {
public:
    int findDuplicate(vector<int>& nums) {
        
        for(int i=0;i<nums.size();i++)
        {
            for(int j=i+1;j<nums.size();j++)
            if(i!=j && nums[i]==nums[j]){
                return nums[j];
            }

        }
        return {};
    }
};
```

### submission-5.cpp

```cpp
class Solution {
public:
    int findDuplicate(vector<int>& nums) {
        
        for(int i=0;i<nums.size();i++)
        {
            for(int j=i+1;j<nums.size();j++)
            if(i!=j && nums[i]==nums[j]){
                return nums[j];
            }

        }
        return {};
    }
};
```
