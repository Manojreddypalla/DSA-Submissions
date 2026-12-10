<!-- dsa-vault 46dfcd30a80387f08f6b7aeef4b68c46091dcdf6ab2663ffb83cb1584fd2d2de -->
# 0102 Binary Tree Level Order Traversal

[Course home](../../Start%20Here.md) · [leet code](../_Index.md)

Repository folder: `leet code/0102-binary-tree-level-order-traversal`

## Problem statement

**[102. Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal)**

**Medium**

---

Given the `root` of a binary tree, return *the level order traversal of its nodes' values*. (i.e., from left to right, level by level).

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/02/19/tree1.jpg)

```
Input: root = [3,9,20,null,null,15,7]
Output: [[3],[9,20],[15,7]]
```

**Example 2:**

```
Input: root = [1]
Output: [[1]]
```

**Example 3:**

```
Input: root = []
Output: []
```

**Constraints:**

* The number of nodes in the tree is in the range `[0, 2000]`.
* `-1000 <= Node.val <= 1000`

## Submissions

### 0102-binary-tree-level-order-traversal.cpp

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
