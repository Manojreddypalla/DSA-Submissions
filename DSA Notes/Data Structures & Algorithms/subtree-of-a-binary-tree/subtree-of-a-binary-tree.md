<!-- dsa-vault cef24ef328960e29eb589057f8fff8bc67ff2093a9c1f541a04896317d45f011 -->
# Subtree Of A Binary Tree

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/subtree-of-a-binary-tree`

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
    bool issame(TreeNode* a, TreeNode* b)
    {
        if(a==nullptr&&b==nullptr)
        {
            return true;
        }

        if(a==nullptr||b==nullptr)
        {
            return false;
        }

        if(a->val!=b->val)
        {
            return false;
        }

        return issame(a->left,b->left)&&issame(a->right,b->right);


    }
    bool isSubtree(TreeNode* root, TreeNode* subRoot) {
        if(root==nullptr)
        {
            return false;
        }

         if(issame(root,subRoot))
         {
            return true;
         }
         return isSubtree(root->right,subRoot)||isSubtree(root->left,subRoot);
    }
};
```
