# Way Too Long Words

## Question

Abbreviate each input word longer than ten characters, and print shorter words unchanged.

[Original question](https://codeforces.com/problemset/problem/71/A)

## Solution

Keep the first and last character and print the count of interior characters between them. For example, documentation becomes d11n. The boundary is strictly greater than ten.

## Complexity

O(total input characters) time and O(maximum word length) working space.

## Submitted code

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

## My notes
