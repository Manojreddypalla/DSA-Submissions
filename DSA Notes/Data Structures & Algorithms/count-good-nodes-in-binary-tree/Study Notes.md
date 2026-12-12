# Count Good Nodes in Binary Tree

## Question

Count nodes whose value is at least every earlier value on their root-to-node path.

[Original question](https://neetcode.io/problems/count-good-nodes-in-binary-tree/question)

## Solution

Pass the path maximum by value to each DFS child so sibling branches are independent. Count the current node before updating that maximum.

## Complexity

O(n) time, O(h) auxiliary space.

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

## My notes
