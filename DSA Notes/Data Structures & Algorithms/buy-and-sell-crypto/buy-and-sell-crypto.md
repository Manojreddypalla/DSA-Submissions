<!-- dsa-vault eb6de596827a15ba0440349b692b440c77d7cafa0a69a53e1312763acb5bce5d -->
# Buy And Sell Crypto

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/buy-and-sell-crypto`

## Submissions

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
