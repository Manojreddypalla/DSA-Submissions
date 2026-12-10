<!-- dsa-vault fdbab181d6595f29a4c1e9b3e81659ebb32abf1ee36f7ece82bd100b76f0a5aa -->
# 0572 Subtree Of Another Tree

[Course home](../../Start%20Here.md) · [leet code](../_Index.md)

Repository folder: `leet code/0572-subtree-of-another-tree`

## Problem statement

**[572. Subtree of Another Tree](https://leetcode.com/problems/subtree-of-another-tree)**

**Easy**

---

Given the roots of two binary trees `root` and `subRoot`, return `true` if there is a subtree of `root` with the same structure and node values of `subRoot` and `false` otherwise.

A subtree of a binary tree `tree` is a tree that consists of a node in `tree` and all of this node's descendants. The tree `tree` could also be considered as a subtree of itself.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/04/28/subtree1-tree.jpg)

```
Input: root = [3,4,5,1,2], subRoot = [4,1,2]
Output: true
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/04/28/subtree2-tree.jpg)

```
Input: root = [3,4,5,1,2,null,null,null,null,0], subRoot = [4,1,2]
Output: false
```

**Constraints:**

* The number of nodes in the `root` tree is in the range `[1, 2000]`.
* The number of nodes in the `subRoot` tree is in the range `[1, 1000]`.
* `-10⁴ <= root.val <= 10⁴`
* `-10⁴ <= subRoot.val <= 10⁴`

## Submissions

### 0572-subtree-of-another-tree.cpp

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
    
    bool solve(TreeNode*a,TreeNode*b)
    {
        if(a==nullptr&&b==nullptr)
        {
            return true;
        }
        if(a==nullptr||b==nullptr)
        {
            return false;
        }
        if(a->val!=b->val)
        {
            return false;
        }
        return solve(a->right,b->right)&&solve(a->left,b->left);
    }

    
    bool isSubtree(TreeNode* root, TreeNode* subRoot)
    {
        if(root==NULL)
        {
            return false;
        }
        if(solve(root,subRoot))
        {
            return true;
        }

        return isSubtree(root->left,subRoot)||isSubtree(root->right,subRoot);

        
    }
};
```
