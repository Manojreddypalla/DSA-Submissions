# Diameter of Binary Tree

## Question

Find the longest path length measured in edges.

[Original question](https://leetcode.com/problems/diameter-of-binary-tree)

[Statement saved with the submission](../../../leet%20code/0543-diameter-of-binary-tree/README.md)

## Solution

A postorder helper returns subtree height and updates the global best with the sum of its two child heights. Every path has a highest node where its two arms can be evaluated.

## Complexity

O(n) time and O(h) stack space.

## Submitted code

### 0543-diameter-of-binary-tree.cpp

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
    int ans=0;
    int solve(TreeNode * root)
    {
        if(root==nullptr)
        {
            return 0;
        }
        int left,right;
        left=solve(root->left);
        right=solve(root->right);
        ans=max(left+right,ans);
        return max(left,right)+1;
    }
    int diameterOfBinaryTree(TreeNode* root) {
        solve(root);
        return ans;
    }
};
```

## My notes
