<!-- dsa-vault 9b19a5f9434f81151ab2794356f4aba847b70067a47e808a3f57a5670948ea0c -->
# Top K Elements In List

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/top-k-elements-in-list`

## Submissions

### submission-1.cpp

```cpp
class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        unordered_map<int,int>count;
        for(auto i:nums)
        {
            count[i]++;
        }
        vector<pair<int,int>> man;
        for(const auto &i:count)
        {
            man.push_back({i.second,i.first});
        }
        sort(man.rbegin(),man.rend());
        vector<int> results;
        for(int i=0;i<k;i++)
        {
            results.push_back(man[i].second);
        }
        return results;

    }
};
```

### submission-2.cpp

```cpp
class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        unordered_map<int,int>count;
        for(auto i:nums)
        {
            count[i]++;
        }
        vector<pair<int,int>> man;
        for(auto i:count)
        {
            man.push_back({i.second,i.first});
        }
        sort(man.rbegin(),man.rend());
        vector<int> results;
        for(int i=0;i<k;i++)
        {
            results.push_back(man[i].second);
        }
        return results;

    }
};
```

### submission-3.cpp

```cpp
class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        unordered_map<int,int>count;
        for(auto i:nums)
        {
            count[i]++;
        }
        vector<pair<int,int>> man;
        for(auto i:count)
        {
            man.push_back({i.second,i.first});
        }
        sort(man.rbegin(),man.rend());
        vector<int> results;
        for(int i=0;i<k;i++)
        {
            results.push_back(man[i].second);
        }
        return results;

    }
};
```

### submission-4.cpp

```cpp
class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        unordered_map<int,int>count;
        for(auto i:nums)
        {
            count[i]++;
        }
        vector<pair<int,int>> man;
        for(auto i:count)
        {
            man.push_back({i.second,i.first});
        }
        sort(man.rbegin(),man.rend());
        vector<int> results;
        for(int i=0;i<k;i++)
        {
            results.push_back(man[i].second);
        }
        return results;

    }
};
```

### submission-11.cpp

```cpp
class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
       unordered_map<int,int> mp;
       vector<pair<int,int>> p;
       vector<int> res;
       for(auto m:nums){
        mp[m]++;
       }
       for(auto n:mp)
       {
        p.push_back({n.second,n.first});
       }
       sort(p.rbegin(),p.rend());
       for(int i=0;i<k;i++)
       {
        res.push_back(p[i].second);

       }
       return res;

    }
};
```

### submission-12.cpp

```cpp
// class Solution {
// public:
//     vector<int> topKFrequent(vector<int>& nums, int k) {
//        unordered_map<int,int> mp;
//        vector<pair<int,int>> p;
//        vector<int> res;
//        for(auto m:nums){
//         mp[m]++;
//        }
//        for(auto n:mp)
//        {
//         p.push_back({n.second,n.first});
//        }
//        sort(p.rbegin(),p.rend());
//        for(int i=0;i<k;i++)
//        {
//         res.push_back(p[i].second);

//        }
//        return res;

//     }
// };
class Solution {
public:

    vector<int> topKFrequent(vector<int>& nums, int k) {

        // {number, frequency}
        vector<pair<int,int>> p;

        for(int num : nums) {

            bool found = false;

            // search if number already exists
            for(auto &pair : p) {

                if(pair.first == num) {

                    pair.second++;
                    found = true;
                    break;
                }
            }

            // if number not found
            if(!found) {
                p.push_back({num, 1});
            }
        }

        // sort by frequency descending
        sort(p.begin(), p.end(),
            [](pair<int,int>& a, pair<int,int>& b) {
                return a.second > b.second;
            });

        vector<int> res;

        // take top k numbers
        for(int i = 0; i < k; i++) {
            res.push_back(p[i].first);
        }

        return res;
    }
};
```

### submission-13.cpp

```cpp
class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
       unordered_map<int,int> mp;
       vector<pair<int,int>> p;
       vector<int> res;
       for(auto m:nums){
        mp[m]++;
       }
       for(auto n:mp)
       {
        p.push_back({n.second,n.first});
       }
       sort(p.rbegin(),p.rend());
       for(int i=0;i<k;i++)
       {
        res.push_back(p[i].second);

       }
       return res;

    }
};
// class Solution {
// public:

//     vector<int> topKFrequent(vector<int>& nums, int k) {

//         // {number, frequency}
//         vector<pair<int,int>> p;

//         for(int num : nums) {

//             bool found = false;

//             // search if number already exists
//             for(auto &pair : p) {

//                 if(pair.first == num) {

//                     pair.second++;
//                     found = true;
//                     break;
//                 }
//             }

//             // if number not found
//             if(!found) {
//                 p.push_back({num, 1});
//             }
//         }

//         // sort by frequency descending
//         sort(p.begin(), p.end(),
//             [](pair<int,int>& a, pair<int,int>& b) {
//                 return a.second > b.second;
//             });

//         vector<int> res;

//         // take top k numbers
//         for(int i = 0; i < k; i++) {
//             res.push_back(p[i].first);
//         }

//         return res;
//     }
// };
```
