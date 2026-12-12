# Maximum Subarray

## Question

Find the greatest sum of a nonempty contiguous subarray.

[Original question](https://neetcode.io/problems/maximum-subarray/question)

## Solution

Kadane's recurrence decides whether to restart at the current value or extend the best sum ending at the previous index. Initializing from the first value retains the correct answer for all-negative input.

## Complexity

O(n) time, O(1) auxiliary space.

## Submitted code

### submission-4.cpp

```cpp
class Solution {
public:
    int maxSubArray(vector<int>& nums) {

        int maxs = nums[0];

        for(int l = 0; l < nums.size(); l++)
        {
            int sum = 0;

            for(int r = l; r < nums.size(); r++)
            {
                sum += nums[r];

                maxs = max(maxs, sum);
            }
        }

        return maxs;
    }
};
```

### submission-5.cpp

```cpp
class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        int maxs=nums[0];
        for(int i=0;i<nums.size();i++)
        {
            int sum=0;
            for(int j=i;j<nums.size();j++)
            {
                sum+=nums[j];
                maxs=max(maxs,sum);
            }
        }
 return maxs;


    }
};
```

### submission-12.cpp

```cpp
class Solution {
public:
    int maxSubArray(vector<int>& nums) {
    int sum=nums[0];
    int ans=nums[0];
    for(int i=1;i<nums.size();i++)
    {
        sum=max(nums[i],sum+nums[i]);
        
        ans=max(ans,sum);
    }
   

    return ans;
    
    
    
    }
};
```

### submission-13.cpp

```cpp
class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        int sum=nums[0];
        int ans=nums[0];

        for(int i=1;i<nums.size();i++)
        {
            sum=max(nums[i],nums[i]+sum);
            ans=max(sum,ans);
        }
        return ans;
    
    
    
    
    }
};
```

### submission-14.cpp

```cpp
class Solution {
public:
    int maxSubArray(vector<int>& nums) {
    
        int n=nums.size();
       
     
        int sum=0;
        int b=nums[0];
        for(int i=0;i<n;i++)
        {
            sum+=nums[i];
            b=max(sum,b);
            if(sum<0)
            {
                sum=0;
            }
        }
return b;
    }
};
```

### submission-15.cpp

```cpp
class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        int sum=nums[0];
        int ans=nums[0];

        for(int i=1;i<nums.size();i++)
        {
            sum=max(nums[i],nums[i]+sum);
            ans=max(sum,ans);
        }
        return ans;
    
    
    
    
    }
};
```

## My notes
