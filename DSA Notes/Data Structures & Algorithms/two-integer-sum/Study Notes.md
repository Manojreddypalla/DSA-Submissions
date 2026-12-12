# Two Sum

## Question

Return two distinct indices whose values add to the target.

[Original question](https://neetcode.io/problems/two-integer-sum/question)

## Solution

At each index, look up the complement among earlier values before storing the current index. This ordering prevents using the same element twice.

## Complexity

Expected O(n) time and O(n) auxiliary space.

## Submitted code

### submission-3.cpp

```cpp
class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        for(int i=0;i<nums.size();i++)
        {
            for(int j=i+1;j<nums.size();j++)
            {
                if(nums[i]+nums[j]==target)
                {
                    return {i,j};
                }
            }
        }
       
    }
};
```

### submission-10.cpp

```cpp
// class Solution {
// public:
//     vector<int> twoSum(vector<int>& nums, int target) {
//         for(int i=0;i<nums.size();i++)
//         {
//             for(int j=i+1;j<nums.size();j++)
//             {
//                 if(nums[i]+nums[j]==target)
//                 {
//                     return {i,j};
//                 }
//             }
//         }
       
//     }
// };

class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
       unordered_map<int,int> m;
       for(int i=0;i<nums.size();i++)
       {
        int t=target-nums[i];
        if(m.count(t))
        {
                return {m[t],i};
        }

        m[nums[i]]=i;
       }

return {};
       
    }
};
```

### submission-17.py

```python
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ha={}
        for i,v in enumerate(nums):
                if target-v in ha:
                        return [ha[target-v],i]
                else:
                        ha[v]=i        
         
                   
        
```

### submission-18.cpp

```cpp
// class Solution {
// public:
//     vector<int> twoSum(vector<int>& nums, int target) {
//         for(int i=0;i<nums.size();i++)
//         {
//             for(int j=i+1;j<nums.size();j++)
//             {
//                 if(nums[i]+nums[j]==target)
//                 {
//                     return {i,j};
//                 }
//             }
//         }
       
//     }
// };

class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
       unordered_map<int,int> m;
       for(int i=0;i<nums.size();i++)
       {
        int t=target-nums[i];
        if(m.count(t))
        {
                return {m[t],i};
        }

        m[nums[i]]=i;
       }

return {};
       
    }
};
```

### submission-19.cpp

```cpp
// class Solution {
// public:
//     vector<int> twoSum(vector<int>& nums, int target) {
//         for(int i=0;i<nums.size();i++)
//         {
//             for(int j=i+1;j<nums.size();j++)
//             {
//                 if(nums[i]+nums[j]==target)
//                 {
//                     return {i,j};
//                 }
//             }
//         }
       
//     }
// };

class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
      unordered_map<int,int>mp;
      for(int i=0;i<nums.size();i++)
      {
        int t=target-nums[i];
        if(mp.count(t))
        {
            return {mp[t],i};
        }
        else{
            mp[nums[i]]=i;
        }
      }
      return {};
       
    }
};
```

### submission-20.cpp

```cpp
// class Solution {
// public:
//     vector<int> twoSum(vector<int>& nums, int target) {
//         for(int i=0;i<nums.size();i++)
//         {
//             for(int j=i+1;j<nums.size();j++)
//             {
//                 if(nums[i]+nums[j]==target)
//                 {
//                     return {i,j};
//                 }
//             }
//         }
       
//     }
// };

class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
      unordered_map<int,int>mp;
      for(int i=0;i<nums.size();i++)
      {
        int t=target-nums[i];
        if(mp.count(t))
        {
            return {mp[t],i};
        }
        else{
            mp[nums[i]]=i;
        }
      }
      return {};
       
    }
};
```

### submission-21.cpp

```cpp
// class Solution {
// public:
//     vector<int> twoSum(vector<int>& nums, int target) {
//         for(int i=0;i<nums.size();i++)
//         {
//             for(int j=i+1;j<nums.size();j++)
//             {
//                 if(nums[i]+nums[j]==target)
//                 {
//                     return {i,j};
//                 }
//             }
//         }
       
//     }
// };

class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
      unordered_map<int,int>mp;
      for(int i=0;i<nums.size();i++)
      {
        int t=target-nums[i];
        if(mp.count(t))
        {
            return {mp[t],i};
        }
        else{
            mp[nums[i]]=i;
        }
      }
      return {};
       
    }
};
```

### submission-27.cpp

```cpp
class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        for(int i=0;i<nums.size();i++)
        {
          for(int j=i+1;j<nums.size();j++)
          {
            if(nums[i]+nums[j]==target)
            {
              return {i,j};
            }
          }
        }
        return {};
    }
};
```

### submission-28.cpp

```cpp
class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        for(int i=0;i<nums.size();i++)
        {
          for(int j=i+1;j<nums.size();j++)
          {
            if(nums[i]+nums[j]==target)
            {
              return {i,j};
            }
          }
        }
        return {};
    }
};
```

### submission-29.cpp

```cpp
// class Solution {
// public:
//     vector<int> twoSum(vector<int>& nums, int target) {
//         for(int i=0;i<nums.size();i++)
//         {
//             for(int j=i+1;j<nums.size();j++)
//             {
//                 if(nums[i]+nums[j]==target)
//                 {
//                     return {i,j};
//                 }
//             }
//         }
       
//     }
// };

class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
      unordered_map<int,int>mp;
      for(int i=0;i<nums.size();i++)
      {
        int t=target-nums[i];
        if(mp.count(t))
        {
            return {mp[t],i};
        }
        else{
            mp[nums[i]]=i;
        }
      }
      return {};
       
    }
};
```

### submission-30.cpp

```cpp
class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map<int,int>mp;
        for(int i=0;i<nums.size();i++)
        {
              int t=target-nums[i];
              if(mp.count(t))
              {
                return {mp[t],i};
              }
              else{
                mp[nums[i]]=i;
              }
        }
        return {};
        
    }
};
```

## My notes
