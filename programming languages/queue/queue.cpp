#include <iostream>
#include <queue>
using namespace std;

class Queue{
    std::queue<int> queue;
    public:
        void enqueue(int value){
            queue.push(value);
        }
        int dequeue(){
            if(!queue.empty()){
                int front = queue.front();
                queue.pop();
                return front;
            }
            return -1;
        }
        bool isEmpty(){
            return queue.empty();
        }
};

int main(){
    Queue q;
    q.enqueue(40);
    q.enqueue(40);
    cout << q.dequeue() << endl;
    cout << q.dequeue() << endl;
    return 0;
}