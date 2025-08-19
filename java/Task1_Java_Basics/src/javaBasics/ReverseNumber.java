package javaBasics;
import java.util.Scanner;

/*
Tamil Mughilan
Task1- Reverse a number using for loop, while loop and recursion
1. Define 3 functions to reverse the input number
2. First function uses for loop and extract each digit to reverse the number
3. Second function uses while loop to extract digits and reverse them
4. Third function uses recursion and calls itself by updating the number and result in each function call
 */

public class ReverseNumber {
	
	
	public static void main(String[] args) {
		int length = 0;
		Scanner scanner = new Scanner(System.in);
		
		System.out.println("Enter the number to be reversed : ");
		
		int InputNumber = scanner.nextInt();
	
		//Finding the length of the input number
		for(int temp = InputNumber; temp !=0; temp /= 10 ) {
			length++;
		}
		
		scanner.close();
		
		//Calling the function to reverse the number
		int result_for = Reverse_for(InputNumber, length);
		int result_while = Reverse_while(InputNumber, length);
		int result_recursive = Reverse_recursive(InputNumber, 0);
		
		System.out.println("Reversed Number using For loop : "+result_for);
		System.out.println("Reversed Number using while loop : "+result_while);
		System.out.println("Reversed Number using recursion : "+result_recursive);
	}
	
	//Revering a number using for loop
	public static int Reverse_for(int number, int length) {
		int result = 0;
		int digit;
		
		int i = 0;
		for(i = 0; i < length; i++) {
			digit = number % 10;
			result = (result*10) + digit;
			number /= 10;
			
		}
		
		
		return result;
	}
	
	//Reversing a  number using while loop
	public static int Reverse_while(int number, int length) {
		int result = 0;
		int digit;
		
		while(number > 0) {
			digit = number % 10;
			result = (result*10) + digit;
			number /= 10;
		}
		
		
		return result;
	}
	
	
	//Reversing a number using recursion
	public static int Reverse_recursive(int number, int result) {
		
		//Base case
		if(number == 0) {
			return result;
		}
		
		else return Reverse_recursive(number/10, (result * 10) + number % 10);
	}
}
