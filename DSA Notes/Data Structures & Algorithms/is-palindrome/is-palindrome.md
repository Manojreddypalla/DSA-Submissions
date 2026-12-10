<!-- dsa-vault 4a146699ab0ac8103b884063b3ae1e76ec64997a2a2a00bc73ba3a82e6bc0129 -->
# Is Palindrome

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/is-palindrome`

## Submissions

### submission-8.cpp

```cpp
class Solution {
public:
    bool isPalindrome(string s) {
       
       string temp;
       for(int i=0;i<s.size();i++)
       {
        if(isalnum(s[i]))
        {
            temp+=tolower(s[i]);
        }
       }
       string rev=temp;
       reverse(temp.begin(),temp.end());
       return temp==rev;
        
    }
};
```

### submission-9.cpp

```cpp
class Solution {
public:
    bool isPalindrome(string s) {
       
       string temp;
       for(int i=0;i<s.size();i++)
       {
        if(isalnum(s[i]))// if there is space then it is ignored 
        {
            temp+=tolower(s[i]);
        }
       }
       string rev=temp;
       reverse(temp.begin(),temp.end());
       return temp==rev;
        
    }
};
```

### submission-16.cpp

```cpp
// class Solution {
// public:
//     bool isPalindrome(string s) {
       
//        string temp;
//        for(int i=0;i<s.size();i++)
//        {
//         if(isalnum(s[i]))// if there is space then it is ignored 
//         {
//             temp+=tolower(s[i]);
//         }
//        }
//        string rev=temp;
//        reverse(temp.begin(),temp.end());
//        return temp==rev;
        
//     }
// };

class Solution {
public:
    bool isPalindrome(string s) {
       
      int l=0,r=s.length()-1;
      while(l<r)
      {

        while(l<r && !isalnum(s[l]))
        {
            l++;
        }
      

      while(l<r && !isalnum(s[r]))
      {
        r--;
      }
      if(tolower(s[l]) != tolower(s[r]))
      {
        return false;
      }
        l++;
        r--;
     }
      return true;
    }
   
};
```

### submission-17.cpp

```cpp
// class Solution {
// public:
//     bool isPalindrome(string s) {
       
//        string temp;
//        for(int i=0;i<s.size();i++)
//        {
//         if(isalnum(s[i]))// if there is space then it is ignored 
//         {
//             temp+=tolower(s[i]);
//         }
//        }
//        string rev=temp;
//        reverse(temp.begin(),temp.end());
//        return temp==rev;
        
//     }
// };

class Solution {
public:
    bool isPalindrome(string s) {
       
      int l=0,r=s.length()-1;
      while(l<r)
      {

        while(l<r && !isalnum(s[l]))
        {
            l++;
        }
      

      while(l<r && !isalnum(s[r]))
      {
        r--;
      }
      if(tolower(s[l]) != tolower(s[r]))
      {
        return false;
      }
        l++;
        r--;
     }
      return true;
    }
   
};
```
