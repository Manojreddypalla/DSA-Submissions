# Binary Tree Level Order Traversal

## Question

Group values by tree depth from top to bottom, left to right.

[Original question](https://neetcode.io/problems/level-order-traversal-of-binary-tree/question)

## Solution

Snapshot the queue length each round and consume exactly that many nodes. Children enqueued during the round form the next level.

## Complexity

O(n) time, O(w) auxiliary queue space.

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
    vector<vector<int>> levelOrder(TreeNode* root) {
        
         vector<vector<int>> ans;
         if(root==NULL)
         {
            return ans;
         }
         queue<TreeNode*>q;
         q.push(root);
         while(!q.empty())
         {
            int n=q.size();
            vector<int> level;
            for(int i=0;i<n;i++)
            {
                TreeNode*node =q.front();
                q.pop();
                level.push_back(node->val);
                if(node->left)
                {
                    q.push(node->left);
                }
                if(node->right)
                {
                    q.push(node->right);
                }
            }
            ans.push_back(level);

         }
         return ans;
    }
};
```

### submission-5.cpp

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

     vector<vector<int>> ans;
    void solve(TreeNode * root,int level)
    {
        if(root==nullptr)
        {
            return;
        }
        if(ans.size()==level)
        {
            ans.push_back({});
        }
        ans[level].push_back(root->val);
        solve(root->left,level+1);
        solve(root->right,level+1);
        

        

    }
    vector<vector<int>> levelOrder(TreeNode* root) {
        solve(root,0);
        return ans;
    }
};
```

### submission-6.cpp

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
    vector<vector<int>> levelOrder(TreeNode* root) {
        
         vector<vector<int>> ans;
         if(root==NULL)
         {
            return ans;
         }
         queue<TreeNode*>q;
         q.push(root);
         while(!q.empty())
         {
            int n=q.size();
            vector<int> level;
            for(int i=0;i<n;i++)
            {
                TreeNode*node =q.front();
                q.pop();
                level.push_back(node->val);
                if(node->left)
                {
                    q.push(node->left);
                }
                if(node->right)
                {
                    q.push(node->right);
                }
            }
            ans.push_back(level);

         }
         return ans;
    }
};
```

## My notes
