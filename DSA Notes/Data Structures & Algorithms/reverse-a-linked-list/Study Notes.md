# Reverse Linked List

## Question

Reverse a singly linked list and return its new head.

[Original question](https://neetcode.io/problems/reverse-a-linked-list/question)

## Solution

Save the next node before rewriting the current link to point backward. Advance using the saved next node. The final previous pointer is the new head.

## Complexity

O(n) time, O(1) auxiliary space.

## Submitted code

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

## My notes
