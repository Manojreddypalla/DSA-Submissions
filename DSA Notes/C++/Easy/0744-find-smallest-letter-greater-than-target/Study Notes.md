# Find Smallest Letter Greater Than Target

## Question

Find the smallest sorted letter strictly greater than the target, wrapping to the start if necessary.

[Original question](https://leetcode.com/problems/find-smallest-letter-greater-than-target)

[Statement saved with the submission](../../../../C%2B%2B/Easy/0744-find-smallest-letter-greater-than-target/README.md)

## Solution

upper_bound skips all equal letters. If it returns the end iterator, use the first letter.

## Complexity

O(log n) time, O(1) auxiliary space.

## Submitted code

### 0744-find-smallest-letter-greater-than-target.cpp

```cpp
class Solution {
public:
    char nextGreatestLetter(vector<char>& letters, char target) {

        auto it = upper_bound(letters.begin(),letters.end(),target);
        if(it==letters.end())
        {
            return letters[0];
        }
        return *it;
    }
};
```

## My notes
