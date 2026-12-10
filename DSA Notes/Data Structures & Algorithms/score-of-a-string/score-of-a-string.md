<!-- dsa-vault 2093058dd819f2902fc0121ed908519ea0a2a7ebf27010ce762410c8943a0d7f -->
# Score Of A String

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/score-of-a-string`

## Submissions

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
