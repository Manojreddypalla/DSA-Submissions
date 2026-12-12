# Contains Duplicate

## Question

Determine whether any integer appears more than once.

[Original question](https://neetcode.io/problems/duplicate-integer/question)

## Solution

The set-based attempt compares the size of the set with the array length. Any smaller size means at least one repeated element.

## Complexity

Expected O(n) time and O(n) space for the hash-set approach.

## Submitted code

### submission-1.cpp

```cpp
class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        if (nums.size() < 2) return false;
       
    sort(nums.begin(),nums.end());
    for(int i=0;i<nums.size()-1;i++)
    {
        if(nums[i]==nums[i+1])
        {
            return true;
        }
    }
    
    return false;

    
        
    }
};
```

### submission-2.cpp

```cpp
class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
    if (nums.size() < 2) return false;
       
    sort(nums.begin(),nums.end());
    for(int i=0;i<nums.size()-1;i++)
    {
        if(nums[i]==nums[i+1])
        {
            return true;
        }
    }
    
    return false;

    
        
    }
};
```

### submission-3.cpp

```cpp
class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
    if (nums.size() < 2) return false;
       
    sort(nums.begin(),nums.end());
    for(int i=0;i<nums.size()-1;i++)
    {
        if(nums[i]==nums[i+1])
        {
            return true;
        }
    }
    
    return false;

    
        
    }
};
```

### submission-7.cpp

```cpp
// class Solution {
// public:
//     bool hasDuplicate(vector<int>& nums) {
//     if (nums.size() < 2) return false;
       
//     sort(nums.begin(),nums.end());
//     for(int i=0;i<nums.size()-1;i++)
//     {
//         if(nums[i]==nums[i+1])
//         {
//             return true;
//         }
//     }
    
//     return false;

    
        
//     }
// };
class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
    unordered_set<int> s(nums.begin(),nums.end());
    if(nums.size()==s.size()){
        return false;
    }
    else{
        return true;
    }

    
        
    }
};
```

### submission-10.py

```python
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if len(set(nums))==len(nums):
            return False

        return True
```

### submission-11.cpp

```cpp
// class Solution {
// public:
//     bool hasDuplicate(vector<int>& nums) {
//     if (nums.size() < 2) return false;
       
//     sort(nums.begin(),nums.end());
//     for(int i=0;i<nums.size()-1;i++)
//     {
//         if(nums[i]==nums[i+1])
//         {
//             return true;
//         }
//     }
    
//     return false;

    
        
//     }
// };
class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
    unordered_set<int> s(nums.begin(),nums.end());
    if(nums.size()==s.size()){
        return false;
    }
    else{
        return true;
    }

    
        
    }
};
```

### submission-12.cpp

```cpp
class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        unordered_set<int> s(nums.begin(),nums.end());
        if(nums.size()!=s.size())
        {
            return true;
        }
        return false;
    }
};
```

### submission-13.cpp

```cpp
// class Solution {
// public:
//     bool hasDuplicate(vector<int>& nums) {
//     if (nums.size() < 2) return false;
       
//     sort(nums.begin(),nums.end());
//     for(int i=0;i<nums.size()-1;i++)
//     {
//         if(nums[i]==nums[i+1])
//         {
//             return true;
//         }
//     }
    
//     return false;

    
        
//     }
// };
class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
    unordered_set<int> s(nums.begin(),nums.end());
    if(nums.size()==s.size()){
        return false;
    }
    else{
        return true;
    }

    
        
    }
};
```

### submission-14.cpp

```cpp
class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        unordered_set<int> s(nums.begin(),nums.end());
        if(nums.size()!=s.size())
        {
            return true;
        }
        return false;
    }
};
```

### submission-15.cpp

```cpp
class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        unordered_set<int> s(nums.begin(),nums.end());
        if(nums.size()!=s.size())
        {
            return true;
        }
        return false;
    }
};
```

### submission-16.cpp

```cpp
class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        unordered_set<int> s(nums.begin(),nums.end());
        if(nums.size()!=s.size())
        {
            return true;
        }
        return false;
    }
};
```

### submission-18.cpp

```cpp
class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        unordered_set<int> s(nums.begin(),nums.end());
        if(nums.size()!=s.size())
        {
            return true;
        }
        return false;
    }
};
```

### submission-19.cpp

```cpp
class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        unordered_set<int> m(nums.begin(),nums.end());
        if(m.size()!=nums.size())
        {
            return true;
        }
        return false;
    }
};
```

### submission-20.cpp

```cpp
class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        unordered_set<int> m(nums.begin(),nums.end());
        if(m.size()!=nums.size())
        {
            return true;
        }
        return false;
    }
};
```

### submission-21.cpp

```cpp
class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        unordered_set<int> m(nums.begin(),nums.end());
        if(m.size()!=nums.size())
        {
            return true;
        }
        return false;
    }
};
```

## My notes
