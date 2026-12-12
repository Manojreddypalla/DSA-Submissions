# Validate Binary Search Tree

## Question

Determine whether every node obeys the strict ordering imposed by all its ancestors.

[Original question](https://leetcode.com/problems/validate-binary-search-tree)

[Statement saved with the submission](../../../leet%20code/0098-validate-binary-search-tree/README.md)

## Solution

Pass an exclusive lower and upper bound through DFS. A right edge raises the lower bound and a left edge lowers the upper bound. Wide bounds accommodate integer extremes.

## Complexity

O(n) time and O(h) recursion space.

## Submitted code

### 0098-validate-binary-search-tree.cpp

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
     
    bool check(TreeNode* root,long long minn,long long maxx)
    {
        if(root==nullptr)
        {
            return true;
        }
        if(root->val<=minn || root->val>=maxx)
        {
            return false;
        }
        return check(root->right,root->val,maxx)&&check(root->left,minn,root->val);

    

    } 
    bool isValidBST(TreeNode* root) {

        return check(root,LLONG_MIN,LLONG_MAX);
        
    }
};
```

## My notes
