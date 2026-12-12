# Encode and Decode Strings

## Question

Serialize a list of strings so it can be reconstructed exactly, including empty entries and separator characters.

[Original question](https://neetcode.io/problems/string-encode-and-decode/question)

## Solution

One attempt writes a length before each payload; another writes all lengths in a header. Decode consumes exactly the recorded lengths, so a delimiter inside the payload has no special meaning.

## Complexity

Linear processing in the encoded size, with extra storage for the decoded output and, for the header variant, the list of lengths.

## Submitted code

### submission-1.cpp

```cpp
class Solution {
public:

    string encode(vector<string>& strs) {
        string res = "";

        for (string s : strs) {
            res += to_string(s.length()) + "#" + s;
        }

        return res;
    }

    vector<string> decode(string s) {
        vector<string> res;
        int i = 0;

        while (i < s.length()) {
            int j = i;

            // find '#'
            while (s[j] != '#') j++;

            int len = stoi(s.substr(i, j - i));

            j++; // move past '#'

            string word = s.substr(j, len);
            res.push_back(word);

            i = j + len; // move to next string
        }

        return res;
    }
};
```

### submission-3.cpp

```cpp
class Solution {
public:
    string encode(vector<string>& strs) {
        if (strs.empty()) return "";
        vector<int> sizes;
        string res = "";
        for (string& s : strs) {
            sizes.push_back(s.size());
        }
        for (int sz : sizes) {
            res += to_string(sz) + ',';
        }
        res += '#';
        for (string& s : strs) {
            res += s;
        }
        return res;
    }

    vector<string> decode(string s) {
        if (s.empty()) return {};
        vector<int> sizes;
        vector<string> res;
        int i = 0;
        while (s[i] != '#') {
            string cur = "";
            while (s[i] != ',') {
                cur += s[i];
                i++;
            }
            sizes.push_back(stoi(cur));
            i++;
        }
        i++;
        for (int sz : sizes) {
            res.push_back(s.substr(i, sz));
            i += sz;
        }
        return res;
    }
};
```

## My notes
