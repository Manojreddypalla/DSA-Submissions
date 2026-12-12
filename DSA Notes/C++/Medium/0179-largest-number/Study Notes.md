# Largest Number

## Question

Arrange the integer representations to form the largest possible concatenation.

[Original question](https://leetcode.com/problems/largest-number)

[Statement saved with the submission](../../../../C%2B%2B/Medium/0179-largest-number/README.md)

## Solution

Compare a+b with b+a rather than comparing a and b numerically. For 3 and 30, 330 wins. Collapse an all-zero result to one zero.

## Complexity

O(nL log n) comparison time and O(nL) storage for maximum length L.

## Submitted code

### 0179-largest-number.cpp

```cpp
class Solution {
public:

     static bool cmp(string a,string b)
    {
        return a+b>b+a;
    }
    string largestNumber(vector<int>& nums) 
    {
       vector<string> arr;
       for(int num:nums)
       {
        arr.push_back(to_string(num));

       }

       sort(arr.begin(),arr.end(),cmp);

       if(arr[0]=="0")
       {
        return "0";
       }
       string ans ="";
       for(auto mm:arr)
       {
        ans+=mm;


       }
       return ans;
       
    }
};
```

## My notes
