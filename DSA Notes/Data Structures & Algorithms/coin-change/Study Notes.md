# Coin Change

## Question

Find the smallest number of reusable coins needed for an amount, or return -1.

[Original question](https://neetcode.io/problems/coin-change/question)

## Solution

Memoize the best answer for each remaining amount. Try subtracting each denomination; zero costs nothing and a negative remainder is impossible. The sentinel keeps impossible branches from winning.

## Complexity

O(amount × denominations) time and O(amount) auxiliary space.

## Submitted code

### submission-10.cpp

```cpp
class Solution {
public:
    vector<int>dp;
    int solve(vector<int>coins,int amount)
    {
        if(amount ==0){
            return 0;
        }
        if(amount<0)
        {
            return 1e9;
        }
        if(dp[amount]!=-1)
        {
            return dp[amount];
        }
        int mini =1e9;
        for(auto c:coins)
        {
            int rem=amount-c;
            mini=min(1+solve(coins,rem),mini);
        }
        return dp[amount]=mini;
    }

    int coinChange(vector<int>& coins, int amount) {

        dp.resize(amount+1,-1);
        int ans=solve(coins,amount);
        if(ans>=1e9)
        return -1;
        return ans;

        
    }
};
```

### submission-11.cpp

```cpp
class Solution {
public:
int m=1000000000;
    vector<int>dp;
    int solve(vector<int>coins,int amount)
    {
        if(amount ==0){
            return 0;
        }
        if(amount<0)
        {
            return m;
        }
        if(dp[amount]!=-1)
        {
            return dp[amount];
        }
        int mini =m;
        for(auto c:coins)
        {
            int rem=amount-c;
            mini=min(1+solve(coins,rem),mini);
        }
        return dp[amount]=mini;
    }

    int coinChange(vector<int>& coins, int amount) {

        dp.resize(amount+1,-1);
        int ans=solve(coins,amount);
        if(ans>=m){
            return -1;
        }
        return ans;

        
    }
};
```

### submission-12.cpp

```cpp
class Solution {
public:
    int m = 1000000000;
    vector<int> dp;

    int solve(const vector<int>& coins, int amount)
    {
        if (amount == 0)
            return 0;

        if (amount < 0)
            return m;

        if (dp[amount] != -1)
            return dp[amount];

        int mini = m;

        for (auto c : coins)
        {
            int rem = amount - c;

            mini = min(mini, 1 + solve(coins, rem));
        }

        return dp[amount] = mini;
    }

    int coinChange(vector<int>& coins, int amount)
    {
        dp.resize(amount + 1, -1);

        int ans = solve(coins, amount);

        if (ans >= m)
            return -1;

        return ans;
    }
};
```

### submission-13.cpp

```cpp
class Solution {
public:
    int m = 1000000000;
    vector<int> dp;

    int solve(const vector<int>& coins, int amount)
    {
        if (amount == 0)
            return 0;

        if (amount < 0)
            return m;

        if (dp[amount] != -1)
            return dp[amount];

        int mini = m;

        for (auto c : coins)
        {
            int rem = amount - c;

            mini = min(mini, 1 + solve(coins, rem));
        }

        return dp[amount] = mini;
    }

    int coinChange(vector<int>& coins, int amount)
    {
        dp.resize(amount + 1, -1);

        int ans = solve(coins, amount);

        if (ans >= m)
            return -1;

        return ans;
    }
};
```

## My notes
