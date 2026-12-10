<!-- dsa-vault 8b4f71f6490d06044c80816a26ec68f86144cb508799be83c368582d122a8dd2 -->
# Reverse String

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/reverse-string`

## Submissions

### submission-0.cpp

```cpp
class Solution {
public:
    void reverseString(vector<char>& s) {
         return reverse(s.begin(),s.end());
    }
};
```

### submission-3.cpp

```cpp
class Solution {
public:
    void reverseString(vector<char>& s) {
        int left=0,right=s.size()-1;
        while(left<right)
        {
           char temp=s[left];
            s[left]=s[right];
            s[right]=temp;

            left ++;
            right --;


        }
        
    }
};

```

### submission-5.cpp

```cpp
class Solution {
public:
    void reverseString(vector<char>& s) {
        if(s.size()==0)
        {
            return;
        }
        int i=0;
        int j=s.size()-1;
         char temp;
         
        while(i<j)
        {
            temp=s[i];
            s[i]=s[j];
            s[j]=temp;
            i++;
            j--;
        }
        
    }
};
```
