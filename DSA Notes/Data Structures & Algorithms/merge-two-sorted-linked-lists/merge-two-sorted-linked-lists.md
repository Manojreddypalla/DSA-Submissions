<!-- dsa-vault 90c85f77a16b2ca260a42c7a2a999810f1a161013a5a81ab56e057df06a2be27 -->
# Merge Two Sorted Linked Lists

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/merge-two-sorted-linked-lists`

## Submissions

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
