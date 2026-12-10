<!-- dsa-vault 69e8a8d3f63f1a55fea36ce3cd9fe4a08ade0c30899431c3e975fbe130164eca -->
# Longest Consecutive Sequence

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/longest-consecutive-sequence`

## Submissions

### submission-2.cpp

```cpp
class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        int res=0;
        unordered_set<int> store(nums.begin(),nums.end());
        for(int num:store)
        {
           int length=0,curr=num;
           while(store.find(curr)!=store.end())
           {
           curr ++;
           length++;
        
           }
            res=max(res,length);

        }
        
return res;
    }
};
```

### submission-3.java

```java
class Solution {
    public int longestConsecutive(int[] nums) {
        int n=nums.length;
        HashSet<Integer> set=new HashSet<>();
        if(n==0)
        {
            return 0;
        }
        int ans=0;
        for(int i=0;i<n;i++)
        {
            set.add(nums[i]);
        }
        int c=0;
        for(int t:nums)
        {
            if(!set.contains(t-1))
            {
                int cur=t;
                c=1;
                while(set.contains(cur+1))
                {
                    c++;
                    cur=cur+1;
                }
                ans=Math.max(ans,c);
            }
        }
        return ans;
    }
}
```

### submission-4.cpp

```cpp
class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        int res=0;
        unordered_set<int> store(nums.begin(),nums.end());
        for(int num:store)
        {
           int length=0,curr=num;
           while(store.find(curr)!=store.end())
           {
           curr ++;
           length++;
        
           }
            res=max(res,length);

        }
        
return res;
    }
};



```

### submission-5.java

```java
class Solution {
    public int longestConsecutive(int[] nums) {
        int n=nums.length;
        HashSet<Integer> set=new HashSet<>();
        if(n==0)
        {
            return 0;
        }
        int ans=0;
        for(int i=0;i<n;i++)
        {
            set.add(nums[i]);
        }
        int c=0;
        for(int t:nums)
        {
            if(!set.contains(t-1))//  extra step 
            {
                int cur=t;
                c=1;
                while(set.contains(cur+1))
                {
                    c++;
                    cur=cur+1;
                }
                ans=Math.max(ans,c);
            }
        }
        return ans;
    }
}

```

### submission-10.cpp

```cpp
// class Solution {
// public:
//     int longestConsecutive(vector<int>& nums) {
//         int res=0;
//         unordered_set<int> store(nums.begin(),nums.end());
//         for(int num:store)
//         {
//            int length=0,curr=num;
//            while(store.find(curr)!=store.end())
//            {
//            curr ++;
//            length++;
        
//            }
//             res=max(res,length);

//         }
        
// return res;
//     }
// };



class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
    unordered_set<int>s(nums.begin(),nums.end());
    int res=0;
    for(auto m:s)
    {
        int length =0 , current = m;
        while(s.find(current)!=s.end())
        {
            length++;
            current++;
        }
        res=max(res,length);
    }
     return res;












    }
};


```

### submission-11.cpp

```cpp
class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        int res=0;
        unordered_set<int> store(nums.begin(),nums.end());
        for(int num:store)
        {
           int length=0,curr=num;
           while(store.find(curr)!=store.end())
           {
           curr ++;
           length++;
        
           }
            res=max(res,length);

        }
        
return res;
    }
};
```
