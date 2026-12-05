// Online C++ compiler to run C++ program online
#include <iostream>
#include<string>
using namespace std;
int main() {
    int n;
    cin>>n;
    // Write C++ code here
   int x=0;
   for(int i=0;i<n;i++)
   {
       string s;
       cin>>s;
       if(s[1]=='+')
       {
           x++;
       }
       else{
           x--;
       }
   }
   cout<<x;

    return 0;
}