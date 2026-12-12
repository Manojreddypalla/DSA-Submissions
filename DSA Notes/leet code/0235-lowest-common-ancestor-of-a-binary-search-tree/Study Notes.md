# Lowest Common Ancestor of a BST

## Question

Find the deepest node with both targets in its subtree, counting a node as its own ancestor.

[Original question](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree)

[Statement saved with the submission](../../../leet%20code/0235-lowest-common-ancestor-of-a-binary-search-tree/README.md)

## Solution

If both target values are smaller or larger, follow that single branch. The first split, including equality with either target, identifies the ancestor.

## Complexity

O(h) time and O(h) recursion space.

## Submitted code

### 0235-lowest-common-ancestor-of-a-binary-search-tree.cpp

```cpp
/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode(int x) : val(x), left(NULL), right(NULL) {}
 * };
 */

class Solution {
public:
    TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
        if(p->val<root->val&&q->val<root->val)
        {
            return lowestCommonAncestor(root->left,p,q);
        }

        else if (p->val>root->val&&q->val>root->val)
        {
            return lowestCommonAncestor(root->right,p,q);
        }

        return root;
    }
};
```

## My notes
