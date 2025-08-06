package stack;
import java.util.Stack;

class MyStack{
    Stack<Integer> stack = new Stack<>();

    public void push(int value){
        stack.push(value);
    }
    public int pop(){
        return stack.isEmpty() ? -1 : stack.pop();
    }
    public boolean isEmpty(){
        return stack.isEmpty();
    }
    public static void main(String[] args){
        MyStack s = new MyStack();
        s.push(10);
        s.push(20);
        System.out.println(s.pop());
        System.out.println(s.pop());
    }
}
