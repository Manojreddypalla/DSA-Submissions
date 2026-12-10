<!-- dsa-vault 57e69ea4f09f980a2e10178c50c458e692e34a8c97beaaa9f89a99e95b36c7f8 -->
# Binary Tree Preorder Traversal

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/binary-tree-preorder-traversal`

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
