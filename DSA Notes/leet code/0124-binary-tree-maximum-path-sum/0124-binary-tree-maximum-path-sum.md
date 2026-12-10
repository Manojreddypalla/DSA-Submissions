<!-- dsa-vault 18a575c358a1ff9550d67a47901d00a279211e1b8e2633729acecfc01b447164 -->
# 0124 Binary Tree Maximum Path Sum

[Course home](../../Start%20Here.md) · [leet code](../_Index.md)

Repository folder: `leet code/0124-binary-tree-maximum-path-sum`

## Problem statement

**[124. Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum)**

**Hard**

---

A **path** in a binary tree is a sequence of nodes where each pair of adjacent nodes in the sequence has an edge connecting them. A node can only appear in the sequence **at most once**. Note that the path does not need to pass through the root.

The **path sum** of a path is the sum of the node's values in the path.

Given the `root` of a binary tree, return *the maximum **path sum** of any **non-empty** path*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/10/13/exx1.jpg)

```
Input: root = [1,2,3]
Output: 6
Explanation: The optimal path is 2 -> 1 -> 3 with a path sum of 2 + 1 + 3 = 6.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2020/10/13/exx2.jpg)

```
Input: root = [-10,9,20,null,null,15,7]
Output: 42
Explanation: The optimal path is 15 -> 20 -> 7 with a path sum of 15 + 20 + 7 = 42.
```

**Constraints:**

* The number of nodes in the tree is in the range `[1, 3 * 10⁴]`.
* `-1000 <= Node.val <= 1000`

## Submissions

### 0124-binary-tree-maximum-path-sum.cpp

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
    int maxi=INT_MIN;
    int dfs(TreeNode *root)
    {
        if(root==nullptr)
        {
            return 0;
        }
        int currentsum,leftsum,rightsum;
        leftsum=max(0,dfs(root->left));
        rightsum=max(0,dfs(root->right));
        currentsum=leftsum+rightsum+root->val;
        maxi=max(currentsum,maxi);
        return root->val + max(leftsum,rightsum);
    }

  
    int maxPathSum(TreeNode* root) {
        dfs(root);
        return maxi;

       
    }
};
```
