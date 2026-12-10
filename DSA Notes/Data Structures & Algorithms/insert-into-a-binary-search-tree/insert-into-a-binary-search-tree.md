<!-- dsa-vault 9f077a83df98e3ba9f0fb0c411fc1cf02e1e0bed2648d006a3c47f8b5e35e696 -->
# Insert Into A Binary Search Tree

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/insert-into-a-binary-search-tree`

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
