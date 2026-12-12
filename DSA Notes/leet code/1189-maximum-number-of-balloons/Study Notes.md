# Maximum Number of Balloons

## Question

Count how many disjoint copies of the word balloon can be assembled from the input letters.

[Original question](https://leetcode.com/problems/maximum-number-of-balloons)

[Statement saved with the submission](../../../leet%20code/1189-maximum-number-of-balloons/README.md)

## Solution

Count letters and take the minimum number of copies each required letter can support. Halve the counts of l and o because each copy consumes two of each.

## Complexity

O(n) time and O(1) space for the fixed alphabet.

## Submitted code

### 1189-maximum-number-of-balloons.cpp

```cpp
class Solution {
public:
    int maxNumberOfBalloons(string text) {
        unordered_map<char,int>f;
        for(auto c:text)
        {
            f[c]++;
        }
        return min(
            {
                f['b'],
                f['a'],
                f['l']/2,
                f['o']/2,
                f['n']
            }
        );
    }
};
```

## My notes
