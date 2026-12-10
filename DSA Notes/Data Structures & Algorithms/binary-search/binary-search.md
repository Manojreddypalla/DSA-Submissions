<!-- dsa-vault 4ece38610d464a9ab5c08420ee25e5705bf83573568939ad37dca0af3758cc8a -->
# Binary Search

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/binary-search`

## Submissions

### submission-7.cpp

```cpp
class Solution {
public:
    int search(vector<int>& nums, int target) {
     int low =0;
     int high=nums.size()-1;
     int m=(low+high)/2;
     if(nums[m]==target)
     {
        return m;
     }
     while(low<=high)
     {
        m=(low+high)/2;
          if(nums[m] == target)
            {
                return m;
            }
        if(target>nums[m])
        {
            low=m+1;

        }
        else{
            high=m-1;
        }



     }
     return -1;
     
  }
};
```

### submission-8.cpp

```cpp
class Solution {
public:
    int search(vector<int>& nums, int target) {
     int low =0;
     int high=nums.size()-1;
     int m=(low+high)/2;
     if(nums[m]==target)
     {
        return m;
     }
     while(low<=high)
     {
        m=(low+high)/2;
          if(nums[m] == target)
            {
                return m;
            }
        if(target>nums[m])
        {
            low=m+1;

        }
        else{
            high=m-1;
        }



     }
     return -1;
     
  }
};
```

### submission-10.cpp

```cpp
class Solution {
public:
    int search(vector<int>& nums, int target) {
     int low =0;
     int high=nums.size()-1;
     int m=(low+high)/2;
     if(nums[m]==target)
     {
        return m;
     }
     while(low<=high)
     {
        m=(low+high)/2;
          if(nums[m] == target)
            {
                return m;
            }
        if(target>nums[m])
        {
            low=m+1;

        }
        else{
            high=m-1;
        }



     }
     return -1;
     
  }
};
```

### submission-13.cpp

```cpp
class Solution {
public:
    int search(vector<int>& nums, int target) {
       int l,m,h;
       l=0;
       h=nums.size()-1;
       m=(l+h)/2;
       if(nums[m]==target)
       {
        return m;
       }
       while(l<=h)
       {
        m=(l+h)/2;
        if(nums[m]==target)

        {
            return m;
        }
        if(target>nums[m])
        {
            l=m+1;
        }
        else{
            h=m-1;
        }




       }
       
       return -1;
    }
};
```
