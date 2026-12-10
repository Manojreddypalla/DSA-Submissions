<!-- dsa-vault a5bcd6c49b6ca4fcfd978cf39afaea820c15f2561f990b22a141bd6fbca9bc22 -->
# Kth Largest Integer In A Stream

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/kth-largest-integer-in-a-stream`

## Submissions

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
