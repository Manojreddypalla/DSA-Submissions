# Binary Tree Inorder Traversal

## Question

Return node values in left, root, right order.

[Original question](https://neetcode.io/problems/binary-tree-inorder-traversal/question)

## Solution

The recursive helper visits the left child, appends the current value, then visits the right child. An empty subtree contributes nothing.

## Complexity

O(n) time, O(h) auxiliary stack space.

## Submitted code

### submission-2.cpp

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
    void inorder(vector<int>&ans,TreeNode* root)
    {
        if(root==nullptr)
        {
            return;
        }
        inorder(ans,root->left);
        ans.push_back(root->val);
        inorder(ans,root->right);
       

    }
    vector<int> inorderTraversal(TreeNode* root) {
        vector<int> ans;
        inorder(ans,root);
        return ans;

        
    }
};
```

## My notes
