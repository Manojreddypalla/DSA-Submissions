# Longest Repeating Character Replacement

## Question

Find the longest substring that can be made uniform with at most k replacements.

[Original question](https://neetcode.io/problems/longest-repeating-substring-with-replacement/question)

## Solution

Enumerate each starting point and extend it while tracking the largest character count. The changes needed equal substring length minus that count.

## Complexity

O(n²) expected time, O(kinds) extra space for the frequency map.

## Submitted code

### submission-0.cpp

```cpp
class Solution {
public:
    int characterReplacement(string s, int k) {
        int res = 0;
        for (int i = 0; i < s.size(); i++) {
            unordered_map<char, int> count;
            int maxf = 0;
            for (int j = i; j < s.size(); j++) {
                count[s[j]]++;
                maxf = max(maxf, count[s[j]]);
                if ((j - i + 1) - maxf <= k) {
                    res = max(res, j - i + 1);
                }
            }
        }
        return res;
    }
};
```

## My notes
