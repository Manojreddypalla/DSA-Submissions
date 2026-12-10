<!-- dsa-vault 13a4a6384743fd689c991329b9f6bb51d0aece6203f31718cde88a740e520e74 -->
# Count Good Nodes In Binary Tree

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/count-good-nodes-in-binary-tree`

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

     
     int ans =0;
     void dfs(TreeNode * root,int maxvalue)
     {
        if(root==nullptr)
        {
            return ;
        }
        if(root->val>=maxvalue)
        {
            ans++;
        }
        maxvalue=max(maxvalue,root->val);
        dfs(root->left,maxvalue);
        dfs(root->right,maxvalue);
     }
    int goodNodes(TreeNode* root) {
        dfs(root,root->val);
        return ans;
        
        
    }
};
```
