<!-- dsa-vault 7d0a7e69635e436d28113be25dc95dad7ccde0c1bcde6ec5e3c78d92d3961296 -->
# Append Characters To String To Make Subsequence

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/append-characters-to-string-to-make-subsequence`

## Submissions

### submission-3.cpp

```cpp
class Solution {
public:
    int appendCharacters(string s, string t) {
        int i=0,j=0;
        if(s.size()&& t.size()==0)
        {
            return 0;
        }
        while(i<s.size() && j<t.size())
        {
            if(s[i]==t[j]){
                j++;
            }
            i++;
        }
        return t.size()-j;
        
    }
};
```
