<!-- dsa-vault 5a50f67f8affe76f357dca1a5d29469ab3e47e540b6aa807d536dbc87e689c64 -->
# 3699 Number Of Zigzag Arrays I

[Course home](../../../Start%20Here.md) · [Hard](../_Index.md)

Repository folder: `C++/Hard/3699-number-of-zigzag-arrays-i`

## Problem statement

**[3699. Number of ZigZag Arrays I](https://leetcode.com/problems/number-of-zigzag-arrays-i)**

**Hard**

---

You are given three integers `n`, `l`, and `r`.

A **ZigZag** array of length `n` is defined as follows:

* Each element lies in the range `[l, r]`.
* No **two** adjacent elements are equal.
* No **three** consecutive elements form a **strictly increasing** or **strictly decreasing** sequence.

Return the total number of valid **ZigZag** arrays.

Since the answer may be large, return it **modulo** `10⁹ + 7`.

A **sequence** is said to be **strictly increasing** if each element is strictly greater than its previous one (if exists).

A **sequence** is said to be **strictly decreasing** if each element is strictly smaller than its previous one (if exists).

**Example 1:**

**Input:** n = 3, l = 4, r = 5

**Output:** 2

**Explanation:**

There are only 2 valid ZigZag arrays of length `n = 3` using values in the range `[4, 5]`:

* `[4, 5, 4]`
* `[5, 4, 5]`​​​​​​​

**Example 2:**

**Input:** n = 3, l = 1, r = 3

**Output:** 10

**Explanation:**

There are 10 valid ZigZag arrays of length `n = 3` using values in the range `[1, 3]`:

* `[1, 2, 1]`, `[1, 3, 1]`, `[1, 3, 2]`
* `[2, 1, 2]`, `[2, 1, 3]`, `[2, 3, 1]`, `[2, 3, 2]`
* `[3, 1, 2]`, `[3, 1, 3]`, `[3, 2, 3]`

All arrays meet the ZigZag conditions.

**Constraints:**

* `3 <= n <= 2000`
* `1 <= l < r <= 2000`

## Submissions

### 3699-number-of-zigzag-arrays-i.cpp

```cpp
class Solution {
public:
    static constexpr int MOD = 1'000'000'007;

    int zigZagArrays(int n, int l, int r) {
        int m = r - l + 1;

        vector<int> up(m + 1), down(m + 1);

        for (int v = 1; v <= m; v++) {
            up[v] = v - 1;
            down[v] = m - v;
        }

        for (int len = 3; len <= n; len++) {
            vector<int> prefUp(m + 1), prefDown(m + 1);

            for (int i = 1; i <= m; i++) {
                prefUp[i] = (prefUp[i - 1] + up[i]) % MOD;
                prefDown[i] = (prefDown[i - 1] + down[i]) % MOD;
            }

            vector<int> newUp(m + 1), newDown(m + 1);

            for (int v = 1; v <= m; v++) {
                newUp[v] = prefDown[v - 1];

                newDown[v] = prefUp[m];
                newDown[v] -= prefUp[v];
                if (newDown[v] < 0) newDown[v] += MOD;
            }

            up.swap(newUp);
            down.swap(newDown);
        }

        long long ans = 0;
        for (int v = 1; v <= m; v++) {
            ans += up[v];
            ans += down[v];
        }

        return ans % MOD;
    }
};
```
