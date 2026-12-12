# Plus One

## Question

Increment a nonnegative integer given as an array of decimal digits.

[Original question](https://neetcode.io/problems/plus-one/question)

## Solution

The attempt converts digits to long long, adds one, then reconstructs the digits. It can overflow on long valid inputs. Carry propagation from right to left avoids building a bounded integer.

## Complexity

O(n) time and O(n) output space for representable inputs.

## Submitted code

### submission-3.cpp

```cpp
class Solution {
public:
    vector<int> plusOne(vector<int>& digits) {
        long long  numbers =0;
        for (int n:digits)
        {
          numbers=numbers*10+n;            
        }
        numbers=numbers+1;
        vector<int> ans;
        while(numbers>0)
        {
            ans.push_back(numbers%10);
            numbers=numbers/10;
        }
        reverse(ans.begin(),ans.end());
        return ans;
        
        
    }
};
```

## My notes
