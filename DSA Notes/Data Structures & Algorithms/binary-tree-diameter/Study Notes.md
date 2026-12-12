# Diameter of a Binary Tree

## Question

Find the maximum number of edges on any path between two nodes.

[Original question](https://neetcode.io/problems/binary-tree-diameter/question)

## Solution

Return child height to the parent and track the maximum sum of left and right heights at every node. The sum counts the two arms through that node. The longest path need not pass through the root.

## Complexity

O(n) time, O(h) stack space.

## Submitted code

### submission-4.cpp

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
    int ans =0;
    int height(TreeNode* root)
    {
        if(root==nullptr)
        {
            return 0;
        }
        int l,r;
        l=height(root->left);
        r=height(root->right);
        ans=max(ans,l+r);

        return 1+max(l,r);
    }



public:
    int diameterOfBinaryTree(TreeNode* root) {
        
        height(root);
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
    int ans =0;
    int height(TreeNode* root)
    {
        if(root==nullptr)
        {
            return 0;
        }
        int l,r;
        l=height(root->left);
        r=height(root->right);
        ans=max(ans,l+r);

        return 1+max(l,r);
    }



public:
    int diameterOfBinaryTree(TreeNode* root) {
        
        height(root);
        return ans;
        
    }
};
```

### submission-7.cpp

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
    int ans=0;
    int solve(TreeNode *root)
    {
        if(root==nullptr)
        {
            return 0;
        }
        int left ,right;
        left=solve(root->left);
        right=solve(root->right);
        ans=max(left+right,ans);
        return max(left,right)+1;
    }
    int diameterOfBinaryTree(TreeNode* root) {
        solve(root);
        return ans;

    }
};
```

### submission-13.cpp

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
    int ans=0;
    int solve(TreeNode*root)
    {
        if(root==nullptr)
        {
           return 0;   
        }
        
        int left=solve(root->left);
        int right=solve(root->right);
        ans=max(left+right,ans);
        return max(left,right)+1;
        
    }
    
    int diameterOfBinaryTree(TreeNode* root) {
        solve(root);
        return ans;
    }
};
```

### submission-14.cpp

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
    int ans=0;
    int solve(TreeNode*root)
    {
        if(root==nullptr)
        {
           return 0;   
        }
        
        int left=solve(root->left);
        int right=solve(root->right);
        ans=max(left+right,ans);
        return max(left,right)+1;
        
    }
    
    int diameterOfBinaryTree(TreeNode* root) {
        solve(root);
        return ans;
    }
};
```

## My notes
