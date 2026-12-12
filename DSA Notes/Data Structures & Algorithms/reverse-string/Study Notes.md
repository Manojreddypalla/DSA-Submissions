# Reverse String

## Question

Reverse a mutable character array in place.

[Original question](https://neetcode.io/problems/reverse-string/question)

## Solution

Swap the first and last unprocessed characters, move both pointers inward, and stop at the middle.

## Complexity

O(n) time, O(1) auxiliary space.

## Submitted code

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

## My notes
