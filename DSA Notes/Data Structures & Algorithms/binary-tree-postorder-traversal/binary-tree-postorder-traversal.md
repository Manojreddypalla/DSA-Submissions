<!-- dsa-vault a08034396a866c2048cb95c9ee1e5e1931689e3330f510bd7ae6d7852e885d8a -->
# Binary Tree Postorder Traversal

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/binary-tree-postorder-traversal`

## Submissions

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
