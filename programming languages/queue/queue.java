package queue;
import java.util.LinkedList;
import java.util.Queue;

class MyQueue{
    Queue<Integer> queue = new LinkedList<>();

    public void enqueue(int value){
        queue.add(value);
    }

    public int dequeue(){
        return queue.isEmpty() ? -1 : queue.poll();
    }

    public static void main(String[] args){
        MyQueue q = new MyQueue();
        q.enqueue(45);
        q.enqueue(50);
        System.out.println(q.dequeue());
        System.out.println(q.dequeue());
    }
}