# Two Sum II

## Question

Find the one-based indices of two values in a sorted array that add to the target.

[Original question](https://neetcode.io/problems/two-integer-sum-ii/question)

## Solution

Try the extreme pair. Move left inward if the sum is too small and right inward if too large. The source has no final return after the loop and relies on a guaranteed solution.

## Complexity

O(n) time, O(1) auxiliary space.

## Submitted code

### submission-6.cpp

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
                return{left+1,right+1};
            }
            else if (sum<target)
            {
                left++;
            }
            else{
                right--;
            }
        }
        return {};
       
    }
};
```

### submission-8.cpp

```cpp
// class Solution {
// public:
//     vector<int> twoSum(vector<int>& numbers, int target) {
//         int left=0,right=numbers.size()-1;
//         while(left<right)
//         {
//             int sum=numbers[left]+numbers[right];
//             if(sum==target)
//             {
//                 return{left+1,right+1};
//             }
//             else if (sum<target)
//             {
//                 left++;
//             }
//             else{
//                 right--;
//             }
//         }
//         return {};
       
//     }
// };

class Solution {
public:
    vector<int> twoSum(vector<int>& numbers, int target) {
       
       int l=0;
       int r=numbers.size()-1;
       while(l<r)
       {
        int sum =numbers[l]+numbers[r];
        if(sum==target)
        {
            return {l+1,r+1};
        }

        if(sum>target)
        {
            r--;
        }
        else if (sum<target)
        {
            l++;
        }
       }
    }
};



























```

### submission-10.cpp

```cpp
class Solution {
public:
    vector<int> twoSum(vector<int>& numbers, int target) {
        int n=numbers.size();
        int left,right;
        left=0;
        right=n-1;
        while(left<right){
            int sum=numbers[left]+numbers[right];
            if(sum==target)
            {
                return {left+1,right+1};
            }
            else if(sum<target){
                left++;
            }
            else{
                right--;
            }
        }
    }
};
```

## My notes
