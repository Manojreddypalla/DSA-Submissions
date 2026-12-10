<!-- dsa-vault 7248a797d5f6b9767d2a2d55870f287a551d8e8707d2c5cdad2d7cb996268ef6 -->
# Largest Number

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/largest-number`

## Submissions

### submission-1.cpp

```cpp
class Solution {
public:
     static bool cmp(string a,string b)
     {
        return a+b>b+a;
     }
    string largestNumber(vector<int>& nums) 
    {
        vector<string>arr;
        for(auto num:nums)
        {
            arr.push_back(to_string(num));
        }
        sort(arr.begin(),arr.end(),cmp);
        if(arr[0]=="0")
        {
            return "0";
        }

        string ans="";
        for(auto nn:arr)
        {
            ans+=nn;
        }
        return ans;
    }
};
```
