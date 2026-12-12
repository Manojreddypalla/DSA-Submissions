# Merge Two Sorted Lists

## Question

Merge two sorted linked lists while reusing their nodes.

[Original question](https://neetcode.io/problems/merge-two-sorted-linked-lists/question)

## Solution

Use a dummy head and append the smaller current node, advancing only that input. Attach the remaining nonempty suffix after one list runs out.

## Complexity

O(n+m) time, O(1) auxiliary space.

## Submitted code

### submission-3.cpp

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
    ListNode* mergeTwoLists(ListNode* list1, ListNode* list2) {
        ListNode manoj(0);
        ListNode *node =&manoj;
        while(list1 && list2)
        {
            if(list1->val<list2->val)
            {
                node ->next=list1;
                
                list1=list1->next;
            }
            else
            {
                node->next=list2;
                
                list2=list2->next;
                            }
                            node=node->next;

        }
        if(list1)
        {
            node->next=list1;
        }
        else{
            node->next=list2;
        }
        return manoj.next;
    }
};
```

### submission-4.cpp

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
    ListNode* mergeTwoLists(ListNode* list1, ListNode* list2) {
        ListNode manoj(0);
        ListNode *node =&manoj;
        while(list1 && list2)
        {
            if(list1->val<list2->val)
            {
                node ->next=list1;
                
                list1=list1->next;
            }
            else
            {
                node->next=list2;
                
                list2=list2->next;
                            }
                            node=node->next;

        }
        if(list1)
        {
            node->next=list1;
        }
        else{
            node->next=list2;
        }
        return manoj.next;
    }
};
```

### submission-5.cpp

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
    ListNode* mergeTwoLists(ListNode* list1, ListNode* list2) {
        ListNode manoj(0);
        ListNode *node =&manoj;
        while(list1 && list2)
        {
            if(list1->val<list2->val)
            {
                node ->next=list1;
                
                list1=list1->next;
            }
            else
            {
                node->next=list2;
                
                list2=list2->next;
                            }
                            node=node->next;

        }
        if(list1)
        {
            node->next=list1;
        }
        else{
            node->next=list2;
        }
        return manoj.next;
    }
};
```

## My notes
