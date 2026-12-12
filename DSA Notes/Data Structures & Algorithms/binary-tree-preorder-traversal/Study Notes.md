# Binary Tree Preorder Traversal

## Question

Return node values in root, left, right order.

[Original question](https://neetcode.io/problems/binary-tree-preorder-traversal/question)

## Solution

Append the node before recursing into its left and right subtrees. The null check ends each branch.

## Complexity

O(n) time, O(h) auxiliary stack space.

## Submitted code

### submission-0.cpp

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
    void solve(TreeNode*r,vector<int>&a)
    {
        if(r==nullptr){
            return;
        }
        a.push_back(r->val);
        solve(r->left,a);
        solve(r->right,a);

    }
    vector<int> preorderTraversal(TreeNode* root) {
        vector<int>ans;
        solve(root,ans);
        return ans;
        
    }
};
```

## My notes
