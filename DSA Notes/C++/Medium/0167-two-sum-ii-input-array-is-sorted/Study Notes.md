# Two Sum II

## Question

Find two distinct one-based indices whose sorted values add to the target.

[Original question](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted)

[Statement saved with the submission](../../../../C%2B%2B/Medium/0167-two-sum-ii-input-array-is-sorted/README.md)

## Solution

Compare extreme pairs. If the total is too large, the right endpoint cannot pair with any remaining left endpoint; if too small, discard the left endpoint. The inline comment explains the one-based conversion.

## Complexity

O(n) time and O(1) auxiliary space.

## Submitted code

### 0167-two-sum-ii-input-array-is-sorted.cpp

```cpp
class Solution {
public:
    vector<int> twoSum(vector<int>& numbers, int target) {
        int left=0,right=numbers.size()-1;
        while(left<right)
        {
            int sum=numbers[left]+numbers[right];

            if(sum==target)
            {
                return {left+1,right+1};// for index purpose 
            }
            else if(sum>target)
            {
                right--;

            }
            else{
                left ++;
            }
        }
        return {};
    }
};
```

## My notes
