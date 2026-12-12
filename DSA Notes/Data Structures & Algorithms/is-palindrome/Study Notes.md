# Valid Palindrome

## Question

Check whether the alphanumeric content reads the same in both directions, ignoring case.

[Original question](https://neetcode.io/problems/is-palindrome/question)

## Solution

The active attempt moves inward from both ends, skips punctuation, and compares lowercase characters. A commented alternative copies normalized characters and reverses them.

## Complexity

O(n) time, O(1) extra space for two pointers, O(n) for the copy.

## Submitted code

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

## My notes
