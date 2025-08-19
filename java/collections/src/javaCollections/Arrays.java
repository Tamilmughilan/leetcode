package javaCollections;

import java.util.*;

public class Arrays {
	
	private static Scanner scanner = new Scanner(System.in);
	
	public static void main(String[] args) {
		ArrayList<Integer> scores= new ArrayList<>();
		ArrayList<String> players= new ArrayList<>();
		//int score[] = new int[10];
		//String players[] = new String[10];
		
		Map<String, Integer> scoreBoard = new HashMap<>();
		
		
		
		getPlayerDetails(players, scores, scoreBoard);
		
		scanner.close();
		
		sortPlayers(scoreBoard);
		
		getSecondHighestScorer(scoreBoard);
		
		
		
	}
	
	public static void getPlayerDetails(ArrayList<String> players,ArrayList<Integer> score, Map<String, Integer> scoreBoard) {
		System.out.println("Enter number of Players : ");
		int noPlayers = scanner.nextInt();
		scanner.nextLine();
		
		for(int i = 0; i < noPlayers; i++) {
			System.out.println("Enter Name of player  "+ i + " : ");
			String name = scanner.nextLine();
		    players.add(name);
			
			System.out.println("Enter Score of  "+ players.get(i) + " : ");
			int runs = scanner.nextInt();
			score.add(runs);
			scanner.nextLine();
			
			scoreBoard.put(name, runs);
			
		}
		
		
		
		displayScore(scoreBoard);
		
	}
	
	public static void displayScore(Map<String, Integer> scoreBoard) {
		
		for (Map.Entry<String, Integer> entry : scoreBoard.entrySet()) {
			System.out.println("\nName	: " + entry.getKey());
			System.out.println("Score	: " + entry.getValue() + "\n");
		}
		
	}
	
	public static void displayPlayers(ArrayList<String> players) {
		for(String name:players) {
			System.out.print(name+" ");
		}
	}
	
	public static void sortPlayers(Map<String, Integer> scoreBoard) {
		//Convert the map to list
		List<Map.Entry<String, Integer>> sortedPlayers = new ArrayList<>(scoreBoard.entrySet());
		
		sortedPlayers.sort((a,b) -> b.getValue().compareTo(a.getValue()));
		
		System.out.println("\nAfter Sorting : \n");
		for(Map.Entry<String, Integer> entry: sortedPlayers) {
			System.out.println("\nName : " +entry.getKey()+ "\nScore : "+entry.getValue());
		}
	}
	
	public static void getSecondHighestScorer(Map<String, Integer> scoreBoard) {
		int first = Integer.MIN_VALUE;
		int second = Integer.MIN_VALUE;
		String secondHighest = null;
		
		for(Map.Entry<String, Integer> entry: scoreBoard.entrySet()) {
			if(entry.getValue() > first) {
				second = first;
				first = entry.getValue();
				secondHighest = entry.getKey();
				
			}
			else if(entry.getValue() > second && entry.getValue() != first) {
				second = entry.getValue();
				secondHighest = entry.getKey();
			}
		}
		
		if (first == second) {
			System.out.println("Top two scorers have same scores");
		}
		
		else if(secondHighest != null) {
		System.out.println("Second Highest run getter is  "+ secondHighest + " with a score of "+second);
		}
		else {
			System.out.println("There is only one player");
		}
	}

}
