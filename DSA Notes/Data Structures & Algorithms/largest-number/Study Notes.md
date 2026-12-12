# Largest Number

## Question

Reorder nonnegative integers so their concatenated decimal representation is greatest.

[Original question](https://neetcode.io/problems/largest-number/question)

## Solution

Sort strings using a+b > b+a, which compares the two possible orders for any pair. A leading zero after sorting means all values are zero.

## Complexity

O(n log n × L) comparison time for max digit length L, O(nL) storage including output.

## Submitted code

### submission-1.cpp

```cpp
class Solution {
public:
     static bool cmp(string a,string b)
     {
        return a+b>b+a;
     }
    string largestNumber(vector<int>& nums) 
    {
        vector<string>arr;
        for(auto num:nums)
        {
            arr.push_back(to_string(num));
        }
        sort(arr.begin(),arr.end(),cmp);
        if(arr[0]=="0")
        {
            return "0";
        }

        string ans="";
        for(auto nn:arr)
        {
            ans+=nn;
        }
        return ans;
    }
};
```

## My notes
