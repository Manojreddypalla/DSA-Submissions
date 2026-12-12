# Delete Node in a BST

## Question

Delete a key while preserving binary-search-tree order.

[Original question](https://neetcode.io/problems/delete-node-in-a-bst/question)

## Solution

Descend by comparison. Replace a matched node with its only child when possible; with two children, copy its right-subtree minimum and recursively remove that successor.

## Complexity

O(h) time and O(h) recursion space.

## Submitted code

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

## My notes
