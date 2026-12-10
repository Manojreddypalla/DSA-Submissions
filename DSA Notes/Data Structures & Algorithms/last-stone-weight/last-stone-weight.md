<!-- dsa-vault ef07ad5a960e60a8d26db31280a8d6ff5c61a99c98952a1ddd86caa767d02ec4 -->
# Last Stone Weight

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/last-stone-weight`

## Submissions

### submission-0.cpp

```cpp
class Solution {
public:
    int lastStoneWeight(vector<int>& stones) {
        priority_queue<int> pq(stones.begin(),stones.end());
    
    while(pq.size()>1)
    {
        int x,y;
        x=pq.top();pq.pop();
        y=pq.top();pq.pop();
        if(y!=x)
        {
            pq.push(x-y);
        }
    }
    if(pq.empty())
    {
        return 0;
    }
    else
    {
        return pq.top();
    }
    
  }
};
```

### submission-1.cpp

```cpp
class Solution {
public:
    int lastStoneWeight(vector<int>& stones) {
        priority_queue<int> pq(stones.begin(),stones.end());
    
    while(pq.size()>1)
    {
        int x,y;
        x=pq.top();pq.pop();
        y=pq.top();pq.pop();
        if(y!=x)
        {
            pq.push(x-y);
        }
    }
    if(pq.empty())
    {
        return 0;
    }
    else
    {
        return pq.top();
    }
    
  }
};
```

### submission-2.cpp

```cpp
class Solution {
public:
    int lastStoneWeight(vector<int>& stones) {
        priority_queue<int> pq(stones.begin(),stones.end());
    
    while(pq.size()>1)
    {
        int x,y;
        x=pq.top();pq.pop();
        y=pq.top();pq.pop();
        if(y!=x)
        {
            pq.push(x-y);
        }
    }
    if(pq.empty())
    {
        return 0;
    }
    else
    {
        return pq.top();
    }
    
  }
};
```
