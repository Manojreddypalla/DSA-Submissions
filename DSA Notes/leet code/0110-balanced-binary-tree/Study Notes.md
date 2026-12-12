# Balanced Binary Tree

## Question

Check whether subtree heights differ by at most one at every node.

[Original question](https://leetcode.com/problems/balanced-binary-tree)

[Statement saved with the submission](../../../leet%20code/0110-balanced-binary-tree/README.md)

## Solution

Compute both heights and check their difference, then repeat the test on both subtrees. One postorder traversal with a failure marker can avoid recomputing heights.

## Complexity

O(nh) time upper bound and O(h) recursion space.

## Submitted code

### 0110-balanced-binary-tree.cpp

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
    int height(TreeNode*root)
    {
        if(root==nullptr){
            return 0;
        }
        int l,r;
        l=height(root->left);
        r=height(root->right);
        return max(l,r)+1;

    }
   
    bool isBalanced(TreeNode* root) {
        if(root==nullptr)
        {
            return true;
        }
        int l,r;
        l=height(root->left);
        r=height(root->right);
        if(abs(l-r)>1)
        {
            return false;
        }
        bool lb,rb;
        lb=isBalanced(root->left);
        rb=isBalanced(root->right);
        return lb&&rb;
    }
};
```

## My notes
