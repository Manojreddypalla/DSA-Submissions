# Daily Temperatures

## Question

For each day, count days until a strictly warmer one, or give zero if none exists.

[Original question](https://neetcode.io/problems/daily-temperatures/question)

## Solution

The comments describe a stack of unresolved indices. A new temperature pops colder days and sets their answer to the index difference. Equal temperatures stay unresolved.

## Complexity

O(n) time and O(n) auxiliary space.

## Submitted code

### submission-0.cpp

```cpp
class Solution {
public:
    vector<int> dailyTemperatures(vector<int>& temperatures) {

        int n = temperatures.size();

        vector<int> result(n, 0);

        for(int i = 0; i < n; i++) {

            int count = 0;

            for(int j = i + 1; j < n; j++) {

                count++;

                if(temperatures[j] > temperatures[i]) {
                    result[i] = count;
                    break;
                }
            }
        }

        return result;
    }
};
```

### submission-1.cpp

```cpp
// class Solution {
// public:
//     vector<int> dailyTemperatures(vector<int>& temperatures) {

//         int n = temperatures.size();

//         vector<int> result(n, 0);

//         for(int i = 0; i < n; i++) {

//             int count = 0;

//             for(int j = i + 1; j < n; j++) {

//                 count++;

//                 if(temperatures[j] > temperatures[i]) {
//                     result[i] = count;
//                     break;
//                 }
//             }
//         }

//         return result;
//     }
// };

class Solution {
public:

    vector<int> ans;
    vector<int> temp;
    int n;

    int solve(int i, int j) {

        // out of bounds
        if(j >= n)
            return 0;

        // found warmer day
        if(temp[j] > temp[i])
            return j - i;

        // no warmer day ahead from j
        if(ans[j] == 0)
            return 0;

        // jump using already computed answer
        return solve(i, j + ans[j]);
    }

    vector<int> dailyTemperatures(vector<int>& temperatures) {

        temp = temperatures;
        n = temp.size();

        ans.resize(n, 0);

        // right to left
        for(int i = n - 2; i >= 0; i--) {

            ans[i] = solve(i, i + 1);
        }

        return ans;
    }
};
```

### submission-2.cpp

```cpp
// class Solution {
// public:
//     vector<int> dailyTemperatures(vector<int>& temperatures) {

//         int n = temperatures.size();

//         vector<int> result(n, 0);

//         for(int i = 0; i < n; i++) {

//             int count = 0;

//             for(int j = i + 1; j < n; j++) {

//                 count++;

//                 if(temperatures[j] > temperatures[i]) {
//                     result[i] = count;
//                     break;
//                 }
//             }
//         }

//         return result;
//     }
// };


class Solution {
public:
    vector<int> dailyTemperatures(vector<int>& temperatures) {

        int n = temperatures.size();

        // default answer = 0
        vector<int> ans(n, 0);

        // stores indices of unresolved days
        stack<int> st;

        for(int i = 0; i < n; i++) {

            // current temperature resolves
            // previous colder waiting days
            while(!st.empty() &&
                  temperatures[i] > temperatures[st.top()]) {

                int prevIndex = st.top();
                st.pop();

                // distance between current day
                // and resolved previous day
                ans[prevIndex] = i - prevIndex;
            }

            // current day becomes unresolved
            // and waits for future warmer day
            st.push(i);
        }

        return ans;
    }
};
```

### submission-4.cpp

```cpp

class Solution {
public:
    vector<int> dailyTemperatures(vector<int>& temperatures) {

        int n = temperatures.size();

        // default answer = 0
        vector<int> ans(n, 0);

        // stores indices of unresolved days
        stack<int> st;

        for(int i = 0; i < n; i++) {

            // current temperature resolves
            // previous colder waiting days
            while(!st.empty() &&
                  temperatures[i] > temperatures[st.top()]) {

                int prevIndex = st.top();
                st.pop();

                // distance between current day
                // and resolved previous day
                ans[prevIndex] = i - prevIndex;
            }

            // current day becomes unresolved
            // and waits for future warmer day
            st.push(i);
        }

        return ans;
    }
};
```

### submission-5.cpp

```cpp

class Solution {
public:
    vector<int> dailyTemperatures(vector<int>& temperatures) {

        int n = temperatures.size();

        // default answer = 0
        vector<int> ans(n, 0);

        // stores indices of unresolved days
        stack<int> st;

        for(int i = 0; i < n; i++) {

            // current temperature resolves
            // previous colder waiting days
            while(!st.empty() &&
                  temperatures[i] > temperatures[st.top()]) {

                int prevIndex = st.top();
                st.pop();

                // distance between current day
                // and resolved previous day
                ans[prevIndex] = i - prevIndex;
            }

            // current day becomes unresolved
            // and waits for future warmer day
            st.push(i);
        }

        return ans;
    }
};
```

### submission-6.cpp

```cpp

class Solution {
public:
    vector<int> dailyTemperatures(vector<int>& temperatures) {

        int n = temperatures.size();

        // default answer = 0
        vector<int> ans(n, 0);

        // stores indices of unresolved days
        stack<int> st;

        for(int i = 0; i < n; i++) {

            // current temperature resolves
            // previous colder waiting days
            while(!st.empty() &&
                  temperatures[i] > temperatures[st.top()]) {

                int prevIndex = st.top();
                st.pop();

                // distance between current day
                // and resolved previous day
                ans[prevIndex] = i - prevIndex;
            }

            // current day becomes unresolved
            // and waits for future warmer day
            st.push(i);
        }

        return ans;
    }
};
```

## My notes
