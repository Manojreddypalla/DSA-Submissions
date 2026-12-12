# Binary Tree Postorder Traversal

## Question

Return node values in left, right, root order.

[Original question](https://neetcode.io/problems/binary-tree-postorder-traversal/question)

## Solution

Recurse into each child before appending the current node. For a root with two leaf children, both leaves appear before the root.

## Complexity

O(n) time, O(h) auxiliary stack space.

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
    void solve(TreeNode*r,vector<int>&a)
    {
        if(r==nullptr){
            return;
        }
        
        solve(r->left,a);
        solve(r->right,a);
        a.push_back(r->val);

    }
    vector<int> postorderTraversal(TreeNode* root) {
        vector<int>ans;
        solve(root,ans);
        return ans;
        
    }
};
```

## My notes
