# Last Stone Weight

## Question

Repeatedly smash the two heaviest stones and return the final weight or zero.

[Original question](https://neetcode.io/problems/last-stone-weight/question)

## Solution

Use a max-heap. Remove the two largest values and push their difference only if it is nonzero.

## Complexity

O(n log n) time and O(n) auxiliary space.

## Submitted code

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

## My notes
