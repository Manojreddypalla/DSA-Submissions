<!-- dsa-vault db92204277ef78681ad8c5e0c031d276abf84498c3642c66957c879ee8ea5288 -->
# Maximum Subarray

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/maximum-subarray`

## Submissions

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
