# Best Time to Buy and Sell Stock

## Question

Maximize profit from one purchase followed by one sale, or return zero.

[Original question](https://neetcode.io/problems/buy-and-sell-crypto/question)

## Solution

Keep the cheapest purchase encountered as the left pointer and try each later sale with the right pointer. Replace the purchase when the current price is no higher.

## Complexity

O(n) time, O(1) auxiliary space.

## Submitted code

### submission-0.cpp

```cpp
class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int res = 0;
        for (int i = 0; i < prices.size(); i++) {
            int buy = prices[i];
            for (int j = i + 1; j < prices.size(); j++) {
                int sell = prices[j];
                res = max(res, sell - buy);
            }
        }
        return res;
    }
};
```

### submission-6.cpp

```cpp
class Solution {
public:
    int maxProfit(vector<int>& prices) {
       int l=0,r=1;
       int mp=0,p=0;
       while(r<prices.size())
       {
        if(prices[l]<prices[r])
        {
            p=prices[r]-prices[l];
            mp=max(p,mp);
        }
        else{
            l=r;
        }
        r++;
       }
       return mp;
    }
};
```

### submission-7.cpp

```cpp
class Solution {
public:
    int maxProfit(vector<int>& prices) {
       int l=0,r=1;
       int mp=0,p=0;
       while(r<prices.size())
       {
        if(prices[l]<prices[r])
        {
            p=prices[r]-prices[l];
            mp=max(p,mp);
        }
        else{
            l=r;
        }
        r++;
       }
       return mp;
    }
};
```

## My notes
