<!-- dsa-vault d2920b791f2a311d2918d9f6a71a7d25c9331efd90269a6e10d72ea61d76a265 -->
# Sliding Window Maximum

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/sliding-window-maximum`

## Submissions

### submission-0.cpp

```cpp
class Solution {
public:
    vector<int> maxSlidingWindow(vector<int>& nums, int k) {
        vector<int> result;

        for (int i = 0; i <= nums.size() - k; i++) {
            // Step 1: take window
            vector<int> temp;
            for (int j = i; j < i + k; j++) {
                temp.push_back(nums[j]);
            }

            // Step 2: sort the window
            sort(temp.begin(), temp.end());

            // Step 3: take max (last element)
            result.push_back(temp.back());
        }

        return result;
    }
};
```

### submission-1.cpp

```cpp
class Solution {
public:
    vector<int> maxSlidingWindow(vector<int>& nums, int k) {
        vector<int> result;

        for (int i = 0; i <= nums.size() - k; i++) {
            // Step 1: take window
            vector<int> temp;
            for (int j = i; j < i + k; j++) {
                temp.push_back(nums[j]);
            }

            // Step 2: sort the window
            sort(temp.begin(), temp.end());

            // Step 3: take max (last element)
            result.push_back(temp.back());
        }

        return result;
    }
};
```

### submission-2.cpp

```cpp
class Solution {
public:
    vector<int> maxSlidingWindow(vector<int>& nums, int k) {
        vector<int> result;

        for (int i = 0; i <= nums.size() - k; i++) {
            // Step 1: take window
            vector<int> temp;
            for (int j = i; j < i + k; j++) {
                temp.push_back(nums[j]);
            }

            // Step 2: sort the window
            sort(temp.begin(), temp.end());

            // Step 3: take max (last element)
            result.push_back(temp.back());
        }

        return result;
    }
};
```
