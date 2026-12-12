# Product of Array Except Self

## Question

For each index, return the product of all other entries without division.

[Original question](https://neetcode.io/problems/products-of-array-discluding-self/question)

## Solution

The nested-loop attempts skip the current index and multiply the rest from scratch. Prefix and suffix products can reuse shared work without special handling for zero.

## Complexity

O(n²) time and O(1) extra space beyond the output for the nested loops.

## Submitted code

### submission-3.cpp

```cpp
class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) {
        int s=nums.size();
        vector<int> res(s);
        for(int i=0;i<s;i++)
        {  
            int p=1;
         for(int j=0;j<s;j++)
         {
            if(i!=j)
            {
                p*=nums[j];
            }
         }
         res[i]=p;

         


        }
        return res;

    }
};
  
```

### submission-4.cpp

```cpp
class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) {
        int s=nums.size();
        vector<int> res(s);
        for(int i=0;i<s;i++)
        {  
            int p=1;
         for(int j=0;j<s;j++)
         {
            if(i!=j)
            {
                p*=nums[j];
            }
         }
         res[i]=p;

         


        }
        return res;

    }
};
  
```

### submission-6.cpp

```cpp
class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) {
        vector<int> res(nums.size());
        for(int i=0;i<nums.size();i++)
        {
            int p=1;
            for(int j=0;j<nums.size();j++)
            {
                if(i==j)
                {
                    continue;
                }
                else
                {
                    p*=nums[j];
                }
               
            }
             res[i]=p;

        }

        return res;



    }
};
```

### submission-7.cpp

```cpp
class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) {
        vector<int> res(nums.size());
        for(int i=0;i<nums.size();i++)
        {
            int p=1;
            for(int j=0;j<nums.size();j++)
            {
                if(i==j)
                {
                    continue;
                }
                else
                {
                    p*=nums[j];
                }
               
            }
             res[i]=p;

        }

        return res;



    }
};
```

### submission-8.cpp

```cpp
class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) {
        vector<int> res(nums.size());
        for(int i=0;i<nums.size();i++)
        {
            int p=1;
            for(int j=0;j<nums.size();j++)
            {
                if(i==j)
                {
                    continue;
                }
                else
                {
                    p*=nums[j];
                }
               
            }
             res[i]=p;

        }

        return res;



    }
};
```

### submission-9.cpp

```cpp
class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) {
        vector<int> res(nums.size());
        for(int i=0;i<nums.size();i++)
        {
            int p=1;
            for(int j=0;j<nums.size();j++)
            {
                if(i==j)
                {
                    continue;
                }
                else
                {
                    p*=nums[j];
                }
               
            }
             res[i]=p;

        }

        return res;



    }
};
```

## My notes
