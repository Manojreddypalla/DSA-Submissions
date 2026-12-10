<!-- dsa-vault 1044ea9d16f138025f8a0ed0327999133f6357336481f5c4e9a6001a375f3560 -->
# Binary Tree Diameter

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/binary-tree-diameter`

## Submissions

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
