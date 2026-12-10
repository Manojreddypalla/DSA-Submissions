<!-- dsa-vault 38ca8fa72462f76b4fdc85a57349820b26364e86cd8fd69c1ecd2adcf8b51e83 -->
# Reverse A Linked List

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/reverse-a-linked-list`

## Submissions

### submission-7.cpp

```cpp
/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */

class Solution {
public:
    ListNode* reverseList(ListNode* head) {
        ListNode *p = NULL;
        ListNode *Curr=head;
        while(Curr!=NULL)
        {
            ListNode * n=Curr->next;
            Curr->next=p;
            p=Curr;
            Curr=n;
        }
        return p;

        
    }
};
```

### submission-8.cpp

```cpp
/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */

class Solution {
public:
    ListNode* reverseList(ListNode* head) {
        ListNode *p = NULL;
        ListNode *Curr=head;
        while(Curr!=NULL)
        {
            ListNode * n=Curr->next;
            Curr->next=p;
            p=Curr;
            Curr=n;
        }
        return p;

        
    }
};
```

### submission-9.cpp

```cpp
/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */

class Solution {
public:
    ListNode* reverseList(ListNode* head) {
        ListNode *p = NULL;
        ListNode *Curr=head;
        while(Curr!=NULL)
        {
            ListNode * n=Curr->next;
            Curr->next=p;
            p=Curr;
            Curr=n;
        }
        return p;

        
    }
};
```
