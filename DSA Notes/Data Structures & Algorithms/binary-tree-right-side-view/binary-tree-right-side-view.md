<!-- dsa-vault ac70af293be6bfb1d0538f7cbc2ae80de60d7da6ff9906466099d2a87bfe6cb3 -->
# Binary Tree Right Side View

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/binary-tree-right-side-view`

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
    vector<int> rightSideView(TreeNode* root) {
        vector<int>ans;
        if(root==nullptr)
        {
            return ans;
        }
        queue<TreeNode*>q;
        q.push(root);
        while(!q.empty())
         {
            int size=q.size();
            for(int i=0;i<size;i++)
            {
                TreeNode *node=q.front();
                q.pop();
                if(i==size-1)
                {
                    ans.push_back(node->val);

                }
                if(node->left)
                {
                    q.push(node->left);
                }
                if(node->right)
                {
                    q.push(node->right);
                }
            }

         }
         return ans;
    }
};
```
