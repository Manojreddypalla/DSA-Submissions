# Binary Tree Right Side View

## Question

Return the visible value at each depth when looking from the right.

[Original question](https://neetcode.io/problems/binary-tree-right-side-view/question)

## Solution

Take the queue size at the start of each BFS level. Because children enter left before right, the last node popped in that level is the visible one.

## Complexity

O(n) time, O(w) auxiliary space for maximum width w.

## Submitted code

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

## My notes
