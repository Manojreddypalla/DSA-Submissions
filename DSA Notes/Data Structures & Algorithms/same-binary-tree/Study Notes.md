# Same Tree

## Question

Check whether two binary trees have equal structure and corresponding values.

[Original question](https://neetcode.io/problems/same-binary-tree/question)

## Solution

Both null pointers match, exactly one null pointer fails, and unequal values fail. Otherwise require the corresponding left and right subtrees to match.

## Complexity

O(n) time for matching trees and O(h) stack space.

## Submitted code

### submission-5.cpp

```cpp
/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */

class Solution {
public:
    bool isSameTree(TreeNode* p, TreeNode* q) {
        if(p==NULL && q==NULL)
        {
            return true;
        }
        if(p==NULL || q==NULL)
        {
            return false;
        }
        if(p->val!=q->val)
    {
        return false;
    }
    return isSameTree(p->left,q->left)&&isSameTree(p->right,q->right);
        
    }
};
```

### submission-8.cpp

```cpp
/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */

class Solution {
public:
    bool solve(TreeNode* p, TreeNode* q)
    {
        if(p==nullptr&&q==nullptr)
        {
            return true;
        }
        if(p==nullptr||q==nullptr)
        {
            return false;
        }

        if(p->val!=q->val){
            return false;
        }

        return solve(p->left,q->left)&&solve(p->right,q->right);

    }


    bool isSameTree(TreeNode* p, TreeNode* q) {
         return solve(p,q);

    }
};
```

### submission-9.cpp

```cpp
/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */

class Solution {
public:
    bool solve(TreeNode* p, TreeNode* q)
    {
        if(p==nullptr&&q==nullptr)
        {
            return true;
        }
        if(p==nullptr||q==nullptr)
        {
            return false;
        }

        if(p->val!=q->val){
            return false;
        }

        return solve(p->left,q->left)&&solve(p->right,q->right);

    }


    bool isSameTree(TreeNode* p, TreeNode* q) {
         return solve(p,q);

    }
};
```

## My notes
