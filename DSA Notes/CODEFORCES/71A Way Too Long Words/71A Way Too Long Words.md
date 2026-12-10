<!-- dsa-vault 3f366f188fe4bcd74a83748db449a9b470217a5f962199d1d510b90b08fab732 -->
# 71A Way Too Long Words

[Course home](../../Start%20Here.md) · [CODEFORCES](../_Index.md)

Repository folder: `CODEFORCES/71A Way Too Long Words`

## Submissions

### CODE.CPP

```cpp
#include<iostream>
#include<string>
using namespace std;
int main()
{
    int n;
    cin>>n;
    while(n--)
    {
        string s;
        cin>>s;
        if(s.length()<=10)
        {
            cout<<s<<endl;
            
        }
        else{
            cout<<s[0]<<s.length()-2<<s[s.length()-1]<<endl;
        }
    }
}
```
