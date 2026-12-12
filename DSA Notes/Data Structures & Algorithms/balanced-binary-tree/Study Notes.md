# Balanced Binary Tree

## Question

Check whether every node has left and right subtree heights that differ by at most one.

[Original question](https://neetcode.io/problems/balanced-binary-tree/question)

## Solution

The submitted height helper returns one plus the taller child height. The main routine checks the current difference and recurses into both children. Repeated height walks are avoidable by returning a height or failure sentinel from one postorder pass.

## Complexity

O(nh) upper bound with O(h) stack space, where h is tree height.

## Submitted code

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


    int height(TreeNode* root)
    {
        if(root==nullptr){
            return 0 ;
        }
        int left,right;
        left=height(root->left);
        right=height(root->right);
        return 1+max(left,right);

      
    }
public:
    bool isBalanced(TreeNode* root) {
        if(root==NULL){
            return true;
        }
        int lh,rh;
        lh=height(root->left);
        rh=height(root->right);
        if(abs(lh-rh)>1)
        {
            return false;
        }
        bool lb=isBalanced(root->left);
        bool rb=isBalanced(root->right);
         return lb&&rb;

    }
};
```

### submission-10.cpp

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
    int height(TreeNode *root)
    {
        if(root==nullptr)
        {
            return 0;
        }
        int left ,right;
        left = height(root->left);
        right=height(root->right);
        return max(left,right)+1;

    }
    bool isBalanced(TreeNode* root) 
    {
        if(root==nullptr)
        {
            return true;
        }
        
        int left,right;
        left=height(root->left);
        right=height(root->right);
        if(abs(left-right)>1){
            return false;
        }

        bool lb=isBalanced(root->left);
        bool rb=isBalanced(root->right);

        return lb&&rb;


        
        


        
    }
};
```

### submission-11.cpp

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


    int height(TreeNode* root)
    {
        if(root==nullptr){
            return 0 ;
        }
        int left,right;
        left=height(root->left);
        right=height(root->right);
        return 1+max(left,right);

      
    }
public:
    bool isBalanced(TreeNode* root) {
        if(root==NULL){
            return true;
        }
        int lh,rh;
        lh=height(root->left);
        rh=height(root->right);
        if(abs(lh-rh)>1)
        {
            return false;
        }
        bool lb=isBalanced(root->left);
        bool rb=isBalanced(root->right);
         return lb&&rb;

    }
};
```

## My notes
