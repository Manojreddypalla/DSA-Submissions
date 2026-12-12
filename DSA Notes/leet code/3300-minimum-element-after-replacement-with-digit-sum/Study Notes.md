# Minimum Element After Replacement With Digit Sum

## Question

Replace each number with its digit sum and find the smallest result.

[Original question](https://leetcode.com/problems/minimum-element-after-replacement-with-digit-sum)

[Statement saved with the submission](../../../leet%20code/3300-minimum-element-after-replacement-with-digit-sum/README.md)

## Solution

Extract digits with remainder and integer division, then retain the minimum. The initial bound 37 is specific to the problem's input range; a generic version would initialize from the first entry or an integer maximum.

## Complexity

O(total digits) time and O(1) space.

## Submitted code

### 3300-minimum-element-after-replacement-with-digit-sum.cpp

```cpp
class Solution {
public:
    int minElement(vector<int>& nums) {
        int ans = 37;
        for (int num : nums) {
            int dig = 0;
            while (num) {
                dig += num % 10;
                num /= 10;
            }
            ans = min(ans, dig);
        }
        return ans;
    }
};
```

## My notes
