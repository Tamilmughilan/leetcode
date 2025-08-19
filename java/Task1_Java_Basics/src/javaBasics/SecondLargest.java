package javaBasics;
import java.util.Scanner;

/*
Tamil Mughilan
Task1- Find the second largest element in an array
1. Define 2 functions to find the second largest number in an array
2. First function uses bruteforce method by sorting and removing duplicates from the input array
   It finds the second top run getter from the user input
3. Second function updates the largest and second largest in an iteration and returns the second largest
 */

public class SecondLargest {
	public static void main(String[] args) {
		
		int i = 0;
		
		
		Scanner scanner = new Scanner(System.in);
		
		System.out.println("Enter number of players : ");
		
		int num_players = scanner.nextInt();
		
		int[] scores = new int[num_players];
		
		for(i = 0; i < num_players; i++) {
			System.out.println("Enter score of player " + i+1 + " : ");
			scores[i] = scanner.nextInt();
			scanner.close();
			
		}
		
		scanner.close();
		
		
		int[] num_arr = {2,5,6,9,2,3,5,342,54,324,543,54,343};
		
		findSecondLargest_BruteForce( num_arr);
		findSecondLargest(scores);
	}
	
	//Finding the second largest by sorting and removing duplicates
	public static void findSecondLargest_BruteForce(int[] num_arr) {
		int i,j;
		int len = num_arr.length;
		
		//Sorting the array
		for(i = 0; i < len - 1; i++) {
			for(j = 0; j < len - i - 1; j++) {
				if(num_arr[j] > num_arr[j+1]) {
					int temp = num_arr[j];
					num_arr[j] = num_arr[j+1];
					num_arr[j+1] = temp;
							
				}
			}
		}
		
		
		int pointer = 0;
		
		//Removing duplicates
		for(i = 1; i < num_arr.length; i++) {
			if(num_arr[pointer] != num_arr[i]) {
				pointer += 1;
				num_arr[pointer] = num_arr[i];
			}	
		}
		
		
		
		System.out.println("Using Bruteforce way-> Second Largest in the array : " +num_arr[pointer-1]);
	}
	
	//Finding second largest without sorting and removing duplicates
	public static void findSecondLargest(int[] num_arr) {
		
		int first = Integer.MIN_VALUE;
		int second = Integer.MIN_VALUE;
		int i;
		
		for(i = 0; i < num_arr.length; i++) {
			//Case 1
			//Holds the largest and second largest
			if (num_arr[i] > first) {
				second = first;
				first = num_arr[i];
			}
			//Case 2
			//If the number is less than largest but greater than second largest
			else if(num_arr[i] > second && num_arr[i] != first) {
				second = num_arr[i];
			}
		}
		System.out.println("Second Highest score getter : " + second);
	}

}
