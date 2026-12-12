# Insert into a BST

## Question

Insert a new value and return the root of the resulting search tree.

[Original question](https://neetcode.io/problems/insert-into-a-binary-search-tree/question)

## Solution

Walk left for smaller values and right otherwise until a child link is missing. Attach there, or create the root for an empty tree.

## Complexity

O(h) time, O(1) auxiliary space.

## Submitted code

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
    TreeNode* insertIntoBST(TreeNode* root, int val) {
        if(root==nullptr)
        {
            return new TreeNode(val);
        }

        TreeNode *curr = root;
        while(true)
        {
            if(val<curr->val)
            {
                if(curr->left==nullptr)
                {
                    curr->left=new TreeNode(val);
                    break;
                }
                curr=curr->left;
            }
            else{
                if(curr->right==nullptr)
                {
                    curr->right=new TreeNode(val);
                    break;
                }
                curr=curr->right;
            }
        }
        return root;
    }
};
```

## My notes
