# Binary Search

## Question

Return the index of a target in a sorted array or -1 if absent.

[Original question](https://neetcode.io/problems/binary-search/question)

## Solution

Compare the midpoint and discard the half that cannot contain the target. The highest-numbered attempts test a midpoint before the loop, which assumes a nonempty input. Testing inside the loop handles an empty interval naturally.

## Complexity

O(log n) time, O(1) auxiliary space.

## Submitted code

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

## My notes
