<!-- dsa-vault 092f5b5880eb20565a56add7e624d1d6af86cb901d1fcd89a76f41e27b3802f4 -->
# 0110 Balanced Binary Tree

[Course home](../../Start%20Here.md) · [leet code](../_Index.md)

Repository folder: `leet code/0110-balanced-binary-tree`

## Problem statement

**[110. Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree)**

**Easy**

---

Given a binary tree, determine if it is **height-balanced**.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/10/06/balance_1.jpg)

```
Input: root = [3,9,20,null,null,15,7]
Output: true
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2020/10/06/balance_2.jpg)

```
Input: root = [1,2,2,3,3,null,null,4,4]
Output: false
```

**Example 3:**

```
Input: root = []
Output: true
```

**Constraints:**

* The number of nodes in the tree is in the range `[0, 5000]`.
* `-10⁴ <= Node.val <= 10⁴`

## Submissions

### 0110-balanced-binary-tree.cpp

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
    int height(TreeNode*root)
    {
        if(root==nullptr){
            return 0;
        }
        int l,r;
        l=height(root->left);
        r=height(root->right);
        return max(l,r)+1;

    }
   
    bool isBalanced(TreeNode* root) {
        if(root==nullptr)
        {
            return true;
        }
        int l,r;
        l=height(root->left);
        r=height(root->right);
        if(abs(l-r)>1)
        {
            return false;
        }
        bool lb,rb;
        lb=isBalanced(root->left);
        rb=isBalanced(root->right);
        return lb&&rb;
    }
};
```
