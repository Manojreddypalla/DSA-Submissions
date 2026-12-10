<!-- dsa-vault 1c83fbb45e01db9728e9f2e5fd556011b4ded14cf6f1384c107443a4b8a71a4f -->
# Binary Tree Inorder Traversal

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/binary-tree-inorder-traversal`

## Submissions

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
