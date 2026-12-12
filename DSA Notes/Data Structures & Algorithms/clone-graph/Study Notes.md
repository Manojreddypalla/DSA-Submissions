# Clone Graph

## Question

Create an independent copy of the graph reachable from a starting node.

[Original question](https://neetcode.io/problems/clone-graph/question)

## Solution

Create a clone and store it by original pointer before following neighbors. Returning existing copies closes cycles and preserves shared neighbors.

## Complexity

O(V + E) time, O(V) auxiliary space excluding copied graph.

## Submitted code

### submission-3.cpp

```cpp
/*
// Definition for a Node.
class Node {
public:
    int val;
    vector<Node*> neighbors;
    Node() {
        val = 0;
        neighbors = vector<Node*>();
    }
    Node(int _val) {
        val = _val;
        neighbors = vector<Node*>();
    }
    Node(int _val, vector<Node*> _neighbors) {
        val = _val;
        neighbors = _neighbors;
    }
};
*/

class Solution {
public:
    
    unordered_map<Node*,Node*>mp;
    Node* cloneGraph(Node* node) {
        if(node == NULL)
        {
            return NULL;
        }

        if(mp.count(node))
        {
            return mp[node];
        }

        Node * copy =new Node(node->val);
        mp[node]=copy;
        for(Node *b:node->neighbors)
        {
            copy->neighbors.push_back(cloneGraph(b));
        }
     return copy;
        
    }
};
```

## My notes
