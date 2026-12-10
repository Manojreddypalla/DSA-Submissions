<!-- dsa-vault 29c663a0aa5a7e0298e4db155c12e26a701fe2d81d1486e90293b1ea4a60c26e -->
# Delete Node In A Bst

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/delete-node-in-a-bst`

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
    TreeNode *findmin(TreeNode *root)
    {
        while(root->left!=nullptr)
        {
            root=root->left;
        }
        return root;
    }
    TreeNode* deleteNode(TreeNode* root, int key) {
        if(root==nullptr)
        {
            return nullptr;
        }
        if(key<root->val)
        {
            root->left=deleteNode(root->left,key);
        }
       else if(key>root->val)
        {
            root->right=deleteNode(root->right,key);
        }
        
        else
        {
            if(root->left==nullptr)
            {
                TreeNode*temp =root->right;
                delete root;
                return temp;
            }
             if(root->right==nullptr)
            {
                TreeNode*temp = root->left;
                delete root;
                return temp;
            }
            TreeNode*succ=findmin(root->right);
            root->val=succ->val;
            root->right=deleteNode(root->right,succ->val);

        }
        return root;
    }
};
```
