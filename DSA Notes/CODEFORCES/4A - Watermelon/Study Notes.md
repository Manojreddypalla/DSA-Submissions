# Watermelon

## Question

Can a watermelon with integer weight w be divided into two positive pieces of even weight?

[Original question](https://codeforces.com/problemset/problem/4/A)

[Statement saved with the submission](../../../CODEFORCES/4A%20-%20Watermelon/p.md)

## Solution

Even pieces add to an even total. For any even w greater than two, the split 2 and w−2 works. Weight 2 cannot produce two positive even pieces.

## Complexity

O(1) time and space.

## Submitted code

### WATERMELON.CPP

```cpp
#include<iostream>
using namespace std;
int main()
{
    int w;
    cin>>w;
    if(w%2==0&&w>2)
    {
        cout<<"YES";
    }
    else{
        cout<<"NO";
    }
    return 0;
}
```

## My notes
