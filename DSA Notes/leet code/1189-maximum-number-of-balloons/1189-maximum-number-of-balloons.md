<!-- dsa-vault 8903f77119e167d70a95378a7a787844f1a8911f36ac916bd03dac81dc90a480 -->
# 1189 Maximum Number Of Balloons

[Course home](../../Start%20Here.md) · [leet code](../_Index.md)

Repository folder: `leet code/1189-maximum-number-of-balloons`

## Problem statement

**[1189. Maximum Number of Balloons](https://leetcode.com/problems/maximum-number-of-balloons)**

**Easy**

---

Given a string `text`, you want to use the characters of `text` to form as many instances of the word **"balloon"** as possible.

You can use each character in `text` **at most once**. Return the maximum number of instances that can be formed.

**Example 1:**

**![](https://assets.leetcode.com/uploads/2019/09/05/1536_ex1_upd.JPG)**

```
Input: text = "nlaebolko"
Output: 1
```

**Example 2:**

**![](https://assets.leetcode.com/uploads/2019/09/05/1536_ex2_upd.JPG)**

```
Input: text = "loonbalxballpoon"
Output: 2
```

**Example 3:**

```
Input: text = "leetcode"
Output: 0
```

**Constraints:**

* `1 <= text.length <= 10⁴`
* `text` consists of lower case English letters only.

**Note:** This question is the same as  [2287: Rearrange Characters to Make Target String.](https://leetcode.com/problems/rearrange-characters-to-make-target-string/description/)

## Submissions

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
