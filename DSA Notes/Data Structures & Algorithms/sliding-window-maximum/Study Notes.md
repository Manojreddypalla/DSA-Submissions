# Sliding Window Maximum

## Question

Return the greatest element in each consecutive window of length k.

[Original question](https://neetcode.io/problems/sliding-window-maximum/question)

## Solution

The submitted comments outline copying a window, sorting it, and reading its last value. A decreasing deque would retain useful candidates across windows instead of rebuilding each one.

## Complexity

O((n−k+1) × k log(k+1)) time and O(k) workspace for the attempt.

## Submitted code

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

## My notes
