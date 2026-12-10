<!-- dsa-vault af54e84847692690c29896702916646abedd9a3d5d1ead11a7ee6a7270b75fbc -->
# Two Integer Sum Ii

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/two-integer-sum-ii`

## Submissions

### submission-6.cpp

```cpp
class Solution {
public:
    vector<int> twoSum(vector<int>& numbers, int target) {
        int left=0,right=numbers.size()-1;
        while(left<right)
        {
            int sum=numbers[left]+numbers[right];
            if(sum==target)
            {
                return{left+1,right+1};
            }
            else if (sum<target)
            {
                left++;
            }
            else{
                right--;
            }
        }
        return {};
       
    }
};
```

### submission-8.cpp

```cpp
// class Solution {
// public:
//     vector<int> twoSum(vector<int>& numbers, int target) {
//         int left=0,right=numbers.size()-1;
//         while(left<right)
//         {
//             int sum=numbers[left]+numbers[right];
//             if(sum==target)
//             {
//                 return{left+1,right+1};
//             }
//             else if (sum<target)
//             {
//                 left++;
//             }
//             else{
//                 right--;
//             }
//         }
//         return {};
       
//     }
// };

class Solution {
public:
    vector<int> twoSum(vector<int>& numbers, int target) {
       
       int l=0;
       int r=numbers.size()-1;
       while(l<r)
       {
        int sum =numbers[l]+numbers[r];
        if(sum==target)
        {
            return {l+1,r+1};
        }

        if(sum>target)
        {
            r--;
        }
        else if (sum<target)
        {
            l++;
        }
       }
    }
};



























```

### submission-10.cpp

```cpp
class Solution {
public:
    vector<int> twoSum(vector<int>& numbers, int target) {
        int n=numbers.size();
        int left,right;
        left=0;
        right=n-1;
        while(left<right){
            int sum=numbers[left]+numbers[right];
            if(sum==target)
            {
                return {left+1,right+1};
            }
            else if(sum<target){
                left++;
            }
            else{
                right--;
            }
        }
    }
};
```
