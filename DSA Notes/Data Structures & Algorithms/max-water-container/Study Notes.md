# Container With Most Water

## Question

Choose two vertical lines maximizing their separation times the shorter height.

[Original question](https://neetcode.io/problems/max-water-container/question)

## Solution

Start at opposite ends. After evaluating the current area, discard the shorter boundary because a narrower container using it cannot improve the area.

## Complexity

O(n) time, O(1) auxiliary space.

## Submitted code

### submission-11.cpp

```cpp
class Solution {
public:
    int maxArea(vector<int>& heights) {

        int small,max=0,product=0,n=heights.size();
        for(int i=0;i<n;i++)
        {
            for(int j=i+1;j<n;j++)
            
            {
                small=min(heights[i],heights[j]);
                product=small*(j-i);
                if(product>max)
                {
                    max=product;
                }
            }
        }
        return max;
        
    }
};
```

### submission-12.cpp

```cpp
class Solution {
public:
    int maxArea(vector<int>& heights) {

        int small,max,product=0,n=heights.size();
        for(int i=0;i<n;i++)
        {
            for(int j=i+1;j<n;j++)
            
            {
                small=min(heights[i],heights[j]);
                product=small*(j-i);
                if(product>max)
                {
                    max=product;
                }
            }
        }
        return max;
        
    }
};
```

### submission-13.cpp

```cpp
class Solution {
public:
    int maxArea(vector<int>& heights) {

        int small,max,product=0,n=heights.size();
        for(int i=0;i<n;i++)
        {
            for(int j=i+1;j<n;j++)
            
            {
                small=min(heights[i],heights[j]);
                product=small*(j-i);
                if(product>max)
                {
                    max=product;
                }
            }
        }
        return max;
        
    }
};
```

### submission-21.cpp

```cpp
class Solution {
public:
    int maxArea(vector<int>& heights) {

       int left=0,right=heights.size()-1;
       int max=0,product=0;
       
        while(left<right)
       {
        int h=min(heights[left],heights[right]);
        
        product=h*(right-left);
        if(max<product)
        {
            max=product;
        }
        
        if(heights[left]<heights[right])
        {
            left++;
        }
        else{
            right--;
        }

        
       }
       return max;
        
    }
};
```

### submission-24.cpp

```cpp
class Solution {
public:
    int maxArea(vector<int>& heights) {

       int left=0,right=heights.size()-1;
       int max=0,product=0;
       
        while(left<right)
       {
        int h=min(heights[left],heights[right]);
        
        product=h*(right-left);
        if(max<product)
        {
            max=product;
        }
        
        if(heights[left]>heights[right])
        {
            right--;
        }
        else{
            left++;
        }

        
       }
       return max;
        
    }
};
```

## My notes
