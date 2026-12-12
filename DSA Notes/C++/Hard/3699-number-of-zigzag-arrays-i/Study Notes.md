# Number of ZigZag Arrays I

## Question

Count length-n arrays from the allowed value range whose consecutive comparisons alternate strictly.

[Original question](https://leetcode.com/problems/number-of-zigzag-arrays-i)

[Statement saved with the submission](../../../../C%2B%2B/Hard/3699-number-of-zigzag-arrays-i/README.md)

## Solution

Use two DP rows for last comparison up or down. For each new ending value, prefix sums collect smaller endings from down states and suffix sums collect larger endings from up states. Initialize with all strict pairs and apply the modulus each round.

## Complexity

O(nm) time and O(m) space for m=r−l+1.

## Submitted code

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

## My notes
