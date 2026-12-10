<!-- dsa-vault f8bc0259a0224f73e1eb492816bdf305384bbd28ccd1a51d147705f4e2eca102 -->
# 3121 Count The Number Of Special Characters Ii

[Course home](../../Start%20Here.md) · [leet code](../_Index.md)

Repository folder: `leet code/3121-count-the-number-of-special-characters-ii`

## Problem statement

**[3121. Count the Number of Special Characters II](https://leetcode.com/problems/count-the-number-of-special-characters-ii)**

**Medium**

---

You are given a string `word`. A letter `c` is called **special** if it appears **both** in lowercase and uppercase in `word`, and **every** lowercase occurrence of `c` appears before the **first** uppercase occurrence of `c`.

Return the number of**special** lettersin`word`.

**Example 1:**

**Input:** word = "aaAbcBC"

**Output:** 3

**Explanation:**

The special characters are `'a'`, `'b'`, and `'c'`.

**Example 2:**

**Input:** word = "abc"

**Output:** 0

**Explanation:**

There are no special characters in `word`.

**Example 3:**

**Input:** word = "AbBCab"

**Output:** 0

**Explanation:**

There are no special characters in `word`.

**Constraints:**

* `1 <= word.length <= 2 * 10⁵`
* `word` consists of only lowercase and uppercase English letters.

## Submissions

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
