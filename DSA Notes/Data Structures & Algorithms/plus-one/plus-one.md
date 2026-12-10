<!-- dsa-vault c7eb5dfeabbf06fdc1de72ab5813e4d41b543fd18b816e99467bf2a050619cff -->
# Plus One

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/plus-one`

## Submissions

### submission-3.cpp

```cpp
class Solution {
public:
    vector<int> plusOne(vector<int>& digits) {
        long long  numbers =0;
        for (int n:digits)
        {
          numbers=numbers*10+n;            
        }
        numbers=numbers+1;
        vector<int> ans;
        while(numbers>0)
        {
            ans.push_back(numbers%10);
            numbers=numbers/10;
        }
        reverse(ans.begin(),ans.end());
        return ans;
        
        
    }
};
```
