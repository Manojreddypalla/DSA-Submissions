# Maximum Average Subarray I

## Question

Find the maximum average among all contiguous windows of length k.

[Original question](https://leetcode.com/problems/maximum-average-subarray-i)

[Statement saved with the submission](../../../../C%2B%2B/Easy/0643-maximum-average-subarray-i/README.md)

## Solution

Compute the first window sum. Move the window by adding the incoming value and subtracting the outgoing value. Since k is fixed, compare sums and divide the best by k once.

## Complexity

O(n) time, O(1) auxiliary space.

## Submitted code

### 0643-maximum-average-subarray-i.cpp

```cpp
class Solution {
public:
    double findMaxAverage(vector<int>& nums, int k) {
        int sum=0;
        for(int i=0;i<k;i++)
        {
            sum+=nums[i];

        }
        int msum=sum;
        for(int i=k;i<nums.size();i++)
        {
            sum+=nums[i];
            sum-=nums[i-k];
            msum=max(msum,sum);
        }
        return double(msum)/k;
    }
};
```

## My notes
