# Binary Tree Level Order Traversal

## Question

Return values grouped by depth in left-to-right order.

[Original question](https://leetcode.com/problems/binary-tree-level-order-traversal)

[Statement saved with the submission](../../../leet%20code/0102-binary-tree-level-order-traversal/README.md)

## Solution

This attempt uses DFS and appends to an output bucket indexed by depth. Left-first traversal ensures ordering within each bucket even though it visits deeper nodes before some shallower ones.

## Complexity

O(n) time and O(h) stack outside the output.

## Submitted code

### 0102-binary-tree-level-order-traversal.cpp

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

     vector<vector<int>> ans;
    void solve(TreeNode * root,int level)
    {
        if(root==nullptr)
        {
            return;
        }
        if(ans.size()==level)
        {
            ans.push_back({});
        }
        ans[level].push_back(root->val);
        solve(root->left,level+1);
        solve(root->right,level+1);
        

        

    }
    vector<vector<int>> levelOrder(TreeNode* root) {
        solve(root,0);
        return ans;
    }
};
```

## My notes
