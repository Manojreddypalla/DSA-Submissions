# Koko Eating Bananas

## Question

Find the smallest integer eating speed that finishes all piles within the hour limit.

[Original question](https://neetcode.io/problems/eating-bananas/question)

## Solution

Binary search speed. At speed k, sum the rounded-up quotients pile/k. If a speed works, every faster speed works, so seek the first feasible speed.

## Complexity

O(n log M) time for largest pile M, O(1) auxiliary space.

## Submitted code

### submission-5.cpp

```cpp
class Solution {
public:
    
    bool canFinish(vector<int> & piles ,int h , int k)
    {
        int hrs=0;
       for (auto p : piles)
{
    hrs += p / k;

    if (p % k != 0)
        hrs++;
}
         return hrs <=h;
    }
    int minEatingSpeed(vector<int>& piles, int h) {
        int low =1;
        int high= *max_element(piles.begin(),piles.end());
        while(low<=high)
        {
            int mid = low + (high - low) / 2;
            //int mid=(high+low)/2;
            if(canFinish(piles,h,mid))
            {
                high=mid-1;

            }
            else{
                low=mid+1;
            }
        }
        return low;
    }
};
```

### submission-9.cpp

```cpp
class Solution {
public:
    bool can(vector<int> & piles,int h,int speed)
    {
        int hrs=0;
        for(auto banana:piles)
        {
            hrs+=ceil((double)banana/speed);
        }
        return hrs<=h;
    }
    int minEatingSpeed(vector<int>& piles, int h) 
    
    {
        int low =1;
        int high=*max_element(piles.begin(),piles.end());

        while(low<=high)
        {
            int mid=low+(high-low)/2;
            if(can(piles,h,mid))
            {
                high=mid-1;
            }
            else
            {
                low =mid+1;
            }
        }
        return low;
    }
};
```

### submission-12.cpp

```cpp
class Solution {
public:
    bool can(vector<int> & piles,int h,int speed)
    {
        int hrs=0;
        for(auto banana:piles)
        {
            hrs+=ceil((double)banana/speed);
        }
        return hrs<=h;
    }
    int minEatingSpeed(vector<int>& piles, int h) 
    
    {
        int low =1;
        int high=*max_element(piles.begin(),piles.end());

        while(low<=high)
        {
            int mid=low+(high-low)/2;
            if(can(piles,h,mid))
            {
                high=mid-1;
            }
            else
            {
                low =mid+1;
            }
        }
        return low;
    }
};
```

## My notes
