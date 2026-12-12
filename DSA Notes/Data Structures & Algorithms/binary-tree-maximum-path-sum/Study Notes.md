# Binary Tree Maximum Path Sum

## Question

Return the greatest sum along a nonempty path whose endpoints may be anywhere in the tree.

[Original question](https://neetcode.io/problems/binary-tree-maximum-path-sum/question)

## Solution

Clamp negative child contributions to zero. A path ending at the parent can extend only one child arm, but the global candidate through the current node can include both. Initialize the global best below every node value for all-negative trees.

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
    int maxi=INT_MIN;
    int dfs(TreeNode *root)
    {
        if(root==nullptr)
        {
            return 0;
        }
        int currentsum,leftsum,rightsum;
        leftsum=max(0,dfs(root->left));
        rightsum=max(0,dfs(root->right));
        currentsum=leftsum+rightsum+root->val;
        maxi=max(currentsum,maxi);
        return root->val + max(leftsum,rightsum);
    }

  
    int maxPathSum(TreeNode* root) {
        dfs(root);
        return maxi;

       
    }
};
```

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
    int maxi=INT_MIN;
    int dfs(TreeNode *root)
    {
        if(root==nullptr)
        {
            return 0;
        }
        int currentsum,leftsum,rightsum;
        leftsum=max(0,dfs(root->left));
        rightsum=max(0,dfs(root->right));
        currentsum=leftsum+rightsum+root->val;
        maxi=max(currentsum,maxi);
        return root->val + max(leftsum,rightsum);
    }

  
    int maxPathSum(TreeNode* root) {
        dfs(root);
        return maxi;

       
    }
};
```

## My notes
