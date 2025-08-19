package javaBasics;
/*
 Tamil Mughilan
 Task1- Palindrome check
 1. Define 2 functions to check if the input string is palindrome or not
 2. First function uses new memory location for reversing the input string
 3. Second function uses two pointers to point to the first and last letter of a string
    and compare them
  */

import java.util.Scanner;

public class Palindrome {
	
	
	public static void main(String[] args) {
		
		//Getting input from user
		Scanner scanner = new Scanner(System.in);
		
		System.out.print("Enter a String : ");
		
		String input_str = scanner.nextLine();
		
		scanner.close();
		
	
		isPalindrome(input_str);
		isPalindromeInplace(input_str);
	}
	
	//Finding if a string is palindrome with allocating new memory
	public static void isPalindrome(String input_str) {
		String new_str = "";
		
		for(int i = input_str.length()-1; i >=0; i--) {
			new_str += input_str.charAt(i);
		}
		
		
		
		if (input_str.equals(new_str)){
			System.out.println(input_str + " Is a palindrome");
		}
		else {
			System.out.println(input_str + " is not a palindrome");
		}
		
	}
	
	//Finding palindrome without allocating new memory
	public static void isPalindromeInplace(String input_str) {
		
		int left = 0;
		int right = input_str.length() - 1;
		
		while(left <= right) {
			if(input_str.charAt(left) != input_str.charAt(right)) {
				System.out.println(input_str + " is not a palindrome");
				return;
			}
			left++;
			right--;
			
		}
		System.out.println(input_str + " is a palindrome");
		
	}
}

