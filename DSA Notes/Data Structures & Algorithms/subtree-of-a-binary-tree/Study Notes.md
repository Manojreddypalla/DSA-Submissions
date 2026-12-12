# Subtree of Another Tree

## Question

Determine whether any node in the larger tree roots a tree identical to the candidate.

[Original question](https://neetcode.io/problems/subtree-of-a-binary-tree/question)

## Solution

At each possible root, call a structural equality helper. If equality fails, try the same test in each child subtree.

## Complexity

O(nm) worst-case time and O(h₁+h₂) stack space.

## Submitted code

### submission-1.cpp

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
    bool issame(TreeNode* a, TreeNode* b)
    {
        if(a==nullptr&&b==nullptr)
        {
            return true;
        }

        if(a==nullptr||b==nullptr)
        {
            return false;
        }

        if(a->val!=b->val)
        {
            return false;
        }

        return issame(a->left,b->left)&&issame(a->right,b->right);


    }
    bool isSubtree(TreeNode* root, TreeNode* subRoot) {
        if(root==nullptr)
        {
            return false;
        }

         if(issame(root,subRoot))
         {
            return true;
         }
         return isSubtree(root->right,subRoot)||isSubtree(root->left,subRoot);
    }
};
```

## My notes
