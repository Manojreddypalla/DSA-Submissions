# Count the Number of Special Characters II

## Question

Count letters whose lowercase and uppercase versions both occur and whose lowercase occurrences are all earlier.

[Original question](https://leetcode.com/problems/count-the-number-of-special-characters-ii)

[Statement saved with the submission](../../../leet%20code/3121-count-the-number-of-special-characters-ii/README.md)

## Solution

Record the last lowercase index and the first uppercase index for each letter. Both must exist and the last lowercase index must be before the first uppercase index.

## Complexity

O(n) time and O(1) space.

## Submitted code

### 3121-count-the-number-of-special-characters-ii.cpp

```cpp
class Solution {
public:
    int numberOfSpecialChars(string word) {
        
        vector<int> lower(26, -1);
        vector<int> upper(26, INT_MAX);

        for(int i = 0; i < word.size(); i++) {

            char ch = word[i];

            if(islower(ch)) {
                lower[ch - 'a'] = i;
            }
            else {
                upper[ch - 'A'] = min(upper[ch - 'A'], i);
            }
        }

        int count = 0;

        for(int i = 0; i < 26; i++) {

            if(lower[i] != -1 &&
               upper[i] != INT_MAX &&
               lower[i] < upper[i]) {

                count++;
            }
        }

        return count;
    }
};
```

## My notes
