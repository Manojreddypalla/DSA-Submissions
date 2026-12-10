<!-- dsa-vault fbea51734d0571e6abd963414254c0a245cd7df042aece2e0e1c4a8b8e261b9c -->
# Eating Bananas

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/eating-bananas`

## Submissions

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
