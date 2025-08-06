package fncts;

import java.util.Scanner;

public class Main{
    public static int add(int a, int b){
        return a+b;
    }
    public static void main(String[] args){
        Scanner scanner = new Scanner(System.in);

        System.out.println("Enter first number : ");
        int a = scanner.nextInt();

        System.out.println("Enter second number : ");
        int b = scanner.nextInt();

        int result = add(a,b);
        System.out.println("The sum is : "+result);

        scanner.close();
    }
}