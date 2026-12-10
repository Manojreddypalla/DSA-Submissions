<!-- dsa-vault 7d24ce397d1e67b4f14e2cf1a04a3f66dafa8989753ea8b5f2c2cbc127c164f1 -->
# Same Binary Tree

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/same-binary-tree`

## Submissions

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
    bool isSameTree(TreeNode* p, TreeNode* q) {
        if(p==NULL && q==NULL)
        {
            return true;
        }
        if(p==NULL || q==NULL)
        {
            return false;
        }
        if(p->val!=q->val)
    {
        return false;
    }
    return isSameTree(p->left,q->left)&&isSameTree(p->right,q->right);
        
    }
};
```

### submission-8.cpp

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
    bool solve(TreeNode* p, TreeNode* q)
    {
        if(p==nullptr&&q==nullptr)
        {
            return true;
        }
        if(p==nullptr||q==nullptr)
        {
            return false;
        }

        if(p->val!=q->val){
            return false;
        }

        return solve(p->left,q->left)&&solve(p->right,q->right);

    }


    bool isSameTree(TreeNode* p, TreeNode* q) {
         return solve(p,q);

    }
};
```

### submission-9.cpp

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
    bool solve(TreeNode* p, TreeNode* q)
    {
        if(p==nullptr&&q==nullptr)
        {
            return true;
        }
        if(p==nullptr||q==nullptr)
        {
            return false;
        }

        if(p->val!=q->val){
            return false;
        }

        return solve(p->left,q->left)&&solve(p->right,q->right);

    }


    bool isSameTree(TreeNode* p, TreeNode* q) {
         return solve(p,q);

    }
};
```
