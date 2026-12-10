<!-- dsa-vault 4f3fdb79a6b41672a8d48e1d7cad6da800981fd0523176c6d7952e7e514dca3a -->
# Two Integer Sum

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/two-integer-sum`

## Submissions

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
