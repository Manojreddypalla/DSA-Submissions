# Find All Numbers Disappeared in an Array

## Question

Report which values in 1 through n are missing from an array of length n.

[Original question](https://neetcode.io/problems/find-all-numbers-disappeared-in-an-array/question)

## Solution

Store observed values in a set and scan the expected range, emitting each value absent from the set.

## Complexity

Expected O(n) time and O(n) auxiliary space.

## Submitted code

### submission-0.py

```python
class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        set_num=set(nums)
        ret=[]
        for i in range(1,len(nums)+1):
            if i not in set_num:
                ret.append(i)


        return ret        
```

### submission-2.cpp

```cpp
class Solution {
public:
    vector<int> findDisappearedNumbers(vector<int>& nums) {
        unordered_set<int> s(nums.begin(),nums.end());
        vector<int> remaining;
        for(int i=1;i<=nums.size();i++)
        {
            if(!s.count(i))
            {
                remaining.push_back(i);

            }
        }
        return remaining;
        
        
    }
};
```

## My notes
