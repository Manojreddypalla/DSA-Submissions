# Subtree of Another Tree

## Question

Check whether a candidate is exactly equal to the subtree at some node.

[Original question](https://leetcode.com/problems/subtree-of-another-tree)

[Statement saved with the submission](../../../leet%20code/0572-subtree-of-another-tree/README.md)

## Solution

Try every root in the larger tree and recursively compare values and both child shapes. Stop at the first match.

## Complexity

O(nm) worst-case time and O(h₁+h₂) stack space.

## Submitted code

### 0572-subtree-of-another-tree.cpp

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
    
    bool solve(TreeNode*a,TreeNode*b)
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
        return solve(a->right,b->right)&&solve(a->left,b->left);
    }

    
    bool isSubtree(TreeNode* root, TreeNode* subRoot)
    {
        if(root==NULL)
        {
            return false;
        }
        if(solve(root,subRoot))
        {
            return true;
        }

        return isSubtree(root->left,subRoot)||isSubtree(root->right,subRoot);

        
    }
};
```

## My notes
