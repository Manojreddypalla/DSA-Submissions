# Score of a String

## Question

Sum the absolute differences between adjacent character codes.

[Original question](https://neetcode.io/problems/score-of-a-string/question)

## Solution

Visit each adjacent pair once and add the absolute difference. The loop assumes the supplied string is nonempty.

## Complexity

O(n) time, O(1) auxiliary space.

## Submitted code

### submission-4.cpp

```cpp
 
class Solution {
public:
    int scoreOfString(string s) {
        
        int sum=0;
        for(int i=0;i<s.size()-1;i++)
        {
            
           sum+=abs(s[i]-s[i+1]);
        }
        return sum;
    }
};
```

## My notes
