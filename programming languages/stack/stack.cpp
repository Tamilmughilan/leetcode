#include <iostream>
#include <vector>
using namespace std;

class Stack{
    vector<int> stack;
    public:
        void push(int value){
            stack.push_back(value);
        }

        int pop(){
            if (!stack.empty()){
                int top = stack.back();
                stack.pop_back();
                return top;
            }
            return -1;
        }

        bool isEmpty(){
            return stack.empty();
        }
};

int main(){
    Stack s;
    s.push(10);
    s.push(20);
    cout << s.pop() << endl;
    cout << s.pop() << endl;
    return 0;
}