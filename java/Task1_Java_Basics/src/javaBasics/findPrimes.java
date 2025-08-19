package javaBasics;
/*
 Tamil Mughilan 
 Task1 - Finding Prime numbers from an array
 1. Create a function to check if a number is prime of not
 2. For all the numbers in the input call the function to check is it is prime or not.
 */
public class findPrimes {
	public static void main(String[] args) {
		int[] num_arr = {10,20,40,30,7,2,4,11};
		
		int i;
		
		for(i = 0; i < num_arr.length; i++) {
			if(isPrime(num_arr[i])) {
				System.out.println(num_arr[i] + " is a Prime number");
			}
		}
	}
	
	public static boolean isPrime(int num) {
		if (num <=1) return false;
		
		//The factors of a number repeat after half way
		//
		for(int i = 2; i <= Math.sqrt(num); i++) {
			if(num % i == 0) return false;
		}
		
		return true;
		
	}

}
