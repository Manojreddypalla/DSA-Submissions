<!-- dsa-vault 589f780f7e68e5be499881b61406b4545de9b0ee77a38ae0453cc8cf724eb511 -->
# 0543 Diameter Of Binary Tree

[Course home](../../Start%20Here.md) · [leet code](../_Index.md)

Repository folder: `leet code/0543-diameter-of-binary-tree`

## Problem statement

**[543. Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree)**

**Easy**

---

Given the `root` of a binary tree, return *the length of the **diameter** of the tree*.

The **diameter** of a binary tree is the **length** of the longest path between any two nodes in a tree. This path may or may not pass through the `root`.

The **length** of a path between two nodes is represented by the number of edges between them.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/03/06/diamtree.jpg)

```
Input: root = [1,2,3,4,5]
Output: 3
Explanation: 3 is the length of the path [4,2,1,3] or [5,2,1,3].
```

**Example 2:**

```
Input: root = [1,2]
Output: 1
```

**Constraints:**

* The number of nodes in the tree is in the range `[1, 10⁴]`.
* `-100 <= Node.val <= 100`

## Submissions

### 0543-diameter-of-binary-tree.cpp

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
    int solve(TreeNode * root)
    {
        if(root==nullptr)
        {
            return 0;
        }
        int left,right;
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
