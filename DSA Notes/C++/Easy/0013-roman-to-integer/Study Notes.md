# Roman to Integer

## Question

Convert a valid Roman numeral into its decimal value.

[Original question](https://leetcode.com/problems/roman-to-integer)

[Statement saved with the submission](../../../../C%2B%2B/Easy/0013-roman-to-integer/README.md)

## Solution

Map symbols to values. Subtract a symbol if the next is larger, otherwise add it. For IV this gives −1 + 5 = 4.

## Complexity

O(n) time, O(1) auxiliary space.

## Submitted code

### 0013-roman-to-integer.cpp

```cpp
class Solution {
public:
    int romanToInt(string s) {
         unordered_map<char,int> mp = {
            {'I',1},
            {'V',5},
            {'X',10},
            {'L',50},
            {'C',100},
            {'D',500},
            {'M',1000}
        };

        int sum=0;
    for(int i=0;i<s.size();i++)
    {
        if(mp[s[i]]<mp[s[i+1]])
           
           {
            sum-=mp[s[i]]; 
           }
           else
           {
            sum+=mp[s[i]];
           }
    }
        return sum;
    }
};
```

## My notes
