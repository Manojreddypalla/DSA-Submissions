# How Many Numbers Are Smaller Than the Current Number

## Question

For each input element, count how many elements are strictly smaller.

[Original question](https://leetcode.com/problems/how-many-numbers-are-smaller-than-the-current-number)

[Statement saved with the submission](../../../leet%20code/1365-how-many-numbers-are-smaller-than-the-current-number/README.md)

## Solution

Sort a copy and record the first index of each value. Every element before that index is smaller, and equal duplicates do not inflate the count.

## Complexity

O(n log n) time and O(n) auxiliary space.

## Submitted code

### 1365-how-many-numbers-are-smaller-than-the-current-number.cpp

```cpp
class Solution {
public:
    vector<int> smallerNumbersThanCurrent(vector<int>& nums) {
       vector<int> temp;
       temp=nums;
       sort(temp.begin(),temp.end());

       unordered_map<int,int> mp;
       vector<int> res;
       for(int i=0;i<nums.size();i++)
       {
        if(!mp.count(temp[i])) {
          mp[temp[i]] = i;
         }
        

       }
        for(int i = 0; i < nums.size(); i++) {
            res.push_back(mp[nums[i]]);
        }


       return res;


    }
};
```

## My notes
