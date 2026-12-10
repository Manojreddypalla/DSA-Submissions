<!-- dsa-vault 8f2ac4b9bdaa35e682d152ae33cd55e5a83f7169d9bf0064483e4b27e826843d -->
# Binary Tree Maximum Path Sum

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/binary-tree-maximum-path-sum`

## Submissions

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
