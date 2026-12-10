<!-- dsa-vault 3d056e1d677296371650325004de2140a47503cca5fe45908cfa9a9859c62076 -->
# Permutation String

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/permutation-string`

## Submissions

### submission-0.cpp

```cpp
class Solution {
public:
    bool checkInclusion(string s1, string s2) {
        if(s1.size()>s2.size())
        {
            return false;
        }
        vector<int> s1count(26,0);
        vector<int>count(26,0);
        for(auto m:s1)
        {
            s1count[m-'a']++;
        }
         
         int k=s1.size();
        for(int i=0;i<k;i++)
        {
            count[s2[i]-'a']++;
        }

        if(s1count==count)
        {
            return true;
        }

        for(int i=k;i<s2.size();i++)
        {
             count[s2[i]-'a']++;
             count[s2[i-k]-'a']--;
              if(s1count==count)
        {
            return true;
        }

        }
        return false;

    }
};
```
