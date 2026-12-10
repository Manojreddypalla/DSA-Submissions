<!-- dsa-vault 737c98c824cb834f60b131ebedb395e17347e1fec2e9e550e5a85908d12576b0 -->
# Clone Graph

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/clone-graph`

## Submissions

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
