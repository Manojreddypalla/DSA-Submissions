# Sum of Digits of String After Convert

## Question

Translate letters to alphabet positions and apply digit summation k times.

[Original question](https://leetcode.com/problems/sum-of-digits-of-string-after-convert)

[Statement saved with the submission](../../../../C%2B%2B/Easy/1945-sum-of-digits-of-string-after-convert/README.md)

## Solution

Sum the digits of each letter value directly, which performs the first transform without building a giant number. Then repeat digit summation on the accumulated integer.

## Complexity

O(n + Σ digits in later transforms) time and O(1) auxiliary space.

## Submitted code

### 1945-sum-of-digits-of-string-after-convert.cpp

```cpp
class Solution {
public:
    int getLucky(string s, int k) {
      int sum=0;
      for(auto m:s)
      {
        int val=m-'a'+1;
        if(val<10)
        {
            sum+=val;

        }
        else{
            sum+=val/10+val%10;
        }

      }
        while(--k)
        {
            int newsum=0;
            while(sum>0)
            {
                newsum+=sum%10;
                sum=sum/10;
            }
            sum=newsum;
        }

        return sum;




      }
    
};
```

## My notes
