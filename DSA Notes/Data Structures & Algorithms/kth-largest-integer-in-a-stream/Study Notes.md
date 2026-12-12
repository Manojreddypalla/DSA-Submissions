# Kth Largest Element in a Stream

## Question

After each insertion, return the kth largest value seen, counting duplicates.

[Original question](https://neetcode.io/problems/kth-largest-integer-in-a-stream/question)

## Solution

Keep the largest k values in a min-heap. On overflow discard the smallest retained value; the heap top is then the kth largest when k values exist.

## Complexity

O(log(k+1)) time per insertion and O(k) auxiliary space.

## Submitted code

### submission-2.cpp

```cpp
class KthLargest {
public:
    int k;
     std::priority_queue<int ,vector<int>,greater<int>> minh;

    KthLargest(int k, vector<int>& nums) {
        this->k=k;
        
        
        for(auto num:nums)
        {
            add(num);
        }
        
    }
    
    int add(int val) {
        minh.push(val);
        if(minh.size()>k)
        {
            minh.pop();
        }
        return minh.top();

        
    }
};
```

## My notes
