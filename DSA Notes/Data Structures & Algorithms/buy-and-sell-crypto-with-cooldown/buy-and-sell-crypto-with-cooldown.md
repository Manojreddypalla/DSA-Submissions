<!-- dsa-vault efb86537888271bb4a0e851605a2efd48a5da20d5421b9bcf99073e043c2295b -->
# Buy And Sell Crypto With Cooldown

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/buy-and-sell-crypto-with-cooldown`

## Submissions

### submission-3.cpp

```cpp
#include<cstring>
class Solution {
public:
    int dp[1001][2];
    int solve(int i,bool buy,vector<int>&prices)
    {
        if(i>=prices.size())
        {
            return 0;
        }
        if(dp[i][buy]!=-1)
        {
            return dp[i][buy];
        }
        // buying
        if(buy)
        {
            int buying=-prices[i]+solve(i+1,false,prices);
            int hold=solve(i+1,true,prices);
            return dp[i][buy]=max(buying,hold);
        }
        else{
            int selling_shit=+prices[i]+solve(i+2,true,prices);
            int holding_shit=solve(i+1,false,prices);
             return dp[i][buy]=max(selling_shit,holding_shit);

        }
       

    }










    int maxProfit(vector<int>& prices) {
        memset(dp,-1,sizeof(dp));
        return solve(0,true,prices);
        
    }
};
```
