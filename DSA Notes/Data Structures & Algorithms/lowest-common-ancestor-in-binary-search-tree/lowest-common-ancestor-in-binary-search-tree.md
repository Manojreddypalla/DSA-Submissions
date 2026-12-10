<!-- dsa-vault e5e2483d4d5efffea1fe5a78b21e8e226845f3b13bf5795f80f58a39a59f62d4 -->
# Lowest Common Ancestor In Binary Search Tree

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/lowest-common-ancestor-in-binary-search-tree`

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
    TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
        if(p->val<root->val && q-> val < root->val)
        {
            return lowestCommonAncestor(root->left,p,q);
        }

         if(p->val>root->val && q-> val > root->val)
        {
            return lowestCommonAncestor(root->right,p,q);
        }
        return root;
    }
};
```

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
    TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
        if(p->val<root->val&& q->val<root->val)
        {
            return lowestCommonAncestor(root->left,p,q);

        }

        if(p->val>root->val && q->val>root->val)
        {
            return lowestCommonAncestor(root->right,p,q);
        }
        return root;
    }
};
```

### submission-3.cpp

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
    TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
        if(p->val<root->val&& q->val<root->val)
        {
            return lowestCommonAncestor(root->left,p,q);

        }

        if(p->val>root->val && q->val>root->val)
        {
            return lowestCommonAncestor(root->right,p,q);
        }
        return root;
    }
};
```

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
public:
    TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
        if(p->val<root->val&& q->val<root->val)
        {
            return lowestCommonAncestor(root->left,p,q);

        }

        if(p->val>root->val && q->val>root->val)
        {
            return lowestCommonAncestor(root->right,p,q);
        }

        else
        {
        return root;
        }
    }
};
```

### submission-7.cpp

```cpp
class Solution {
public:

    TreeNode* lowestCommonAncestor(TreeNode* root,
                                   TreeNode* p,
                                   TreeNode* q) {

        if (!root || root == p || root == q)
            return root;

        TreeNode* left = lowestCommonAncestor(root->left, p, q);
        TreeNode* right = lowestCommonAncestor(root->right, p, q);

        if (left && right)
            return root;

        return left ? left : right;
    }
};
```
