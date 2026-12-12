# N-Queens

## Question

List boards that place n queens with no shared row, column, or diagonal.

[Original question](https://neetcode.io/problems/n-queens/question)

## Solution

Place one queen per row. Compare a candidate with previously placed queens for column equality and equal row/column distances. At depth n, emit the board.

## Complexity

Exponential search plus O(n²) per emitted board. The recursion and position vector use O(n) space outside output.

## Submitted code

### submission-0.cpp

```cpp
class Solution {
public:

    vector<vector<string>> ans;

    void solve(int row,
               int n,
               vector<string>& board,
               vector<int>& col,
               vector<int>& diag1,
               vector<int>& diag2)
    {
        // ALL QUEENS PLACED
        if(row == n)
        {
            ans.push_back(board);
            return;
        }

        // TRY EVERY COLUMN
        for(int c = 0; c < n; c++)
        {
            // SAFE POSITION?
            if(col[c] == 0 &&
               diag1[row - c + n] == 0 &&
               diag2[row + c] == 0)
            {
                // PLACE QUEEN
                board[row][c] = 'Q';

                col[c] = 1;
                diag1[row - c + n] = 1;
                diag2[row + c] = 1;

                // GO TO NEXT ROW
                solve(row + 1,
                      n,
                      board,
                      col,
                      diag1,
                      diag2);

                // REMOVE QUEEN (BACKTRACK)
                board[row][c] = '.';

                col[c] = 0;
                diag1[row - c + n] = 0;
                diag2[row + c] = 0;
            }
        }
    }

    vector<vector<string>> solveNQueens(int n) {

        vector<vector<string>> ans;

        vector<string> board(n, string(n, '.'));

        vector<int> col(n, 0);

        vector<int> diag1(2 * n, 0);
        vector<int> diag2(2 * n, 0);

        solve(0,
              n,
              board,
              col,
              diag1,
              diag2);

        return this->ans;
    }
};
```

### submission-1.cpp

```cpp
class Solution {
public:

    vector<vector<string>> ans;

    bool valid(int row,
               int col,
               vector<int>& pos)
    {
        for(int r=0;r<row;r++)
        {
            int c = pos[r];

            if(c == col)
                return false;

            if(abs(r-row) == abs(c-col))
                return false;
        }

        return true;
    }

    void solve(int row,
               int n,
               vector<int>& pos)
    {
        if(row == n)
        {
            vector<string> board(n,string(n,'.'));

            for(int r=0;r<n;r++)
                board[r][pos[r]]='Q';

            ans.push_back(board);
            return;
        }

        for(int col=0;col<n;col++)
        {
            if(valid(row,col,pos))
            {
                pos[row]=col;

                solve(row+1,n,pos);
            }
        }
    }

    vector<vector<string>> solveNQueens(int n)
    {
        vector<int> pos(n);

        solve(0,n,pos);

        return ans;
    }
};
```

### submission-2.cpp

```cpp
class Solution {
public:

    vector<vector<string>> ans;

    bool valid(int row,
               int col,
               vector<int>& pos)
    {
        for(int r=0;r<row;r++)
        {
            int c = pos[r];

            if(c == col)
                return false;

            if(abs(r-row) == abs(c-col))
                return false;
        }

        return true;
    }

    void solve(int row,
               int n,
               vector<int>& pos)
    {
        if(row == n)
        {
            vector<string> board(n,string(n,'.'));

            for(int r=0;r<n;r++)
                board[r][pos[r]]='Q';

            ans.push_back(board);
            return;
        }

        for(int col=0;col<n;col++)
        {
            if(valid(row,col,pos))
            {
                pos[row]=col;

                solve(row+1,n,pos);
            }
        }
    }

    vector<vector<string>> solveNQueens(int n)
    {
        vector<int> pos(n);

        solve(0,n,pos);

        return ans;
    }
};
```

## My notes
