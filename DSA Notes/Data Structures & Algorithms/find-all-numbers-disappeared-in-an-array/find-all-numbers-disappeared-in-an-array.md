<!-- dsa-vault 7488d7a511f5420eef4231cdc9c62bd46259729dd054b44dfac83a582e9e506e -->
# Find All Numbers Disappeared In An Array

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/find-all-numbers-disappeared-in-an-array`

## Submissions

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
