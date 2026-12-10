<!-- dsa-vault 6b37e0cfda06c481012867234be640befd844ac93241354c6d6c0564141a6422 -->
# Products Of Array Discluding Self

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/products-of-array-discluding-self`

## Submissions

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
