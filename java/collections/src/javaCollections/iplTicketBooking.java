package javaCollections;
import java.util.*;


class User{
	String userName;
	int priority;
	
	public User(String userName, int priority) {
		this.userName = userName;
		this.priority = priority;
	}
}

class Stand{
	String standName;
	int availableTickets;
	
	public Stand(String standName,	int availableTickets) {
		this.standName = standName;
		this.availableTickets = availableTickets;
	}
}

class Booking{
	String userName;
	String standName;
	int numberOfTickets;
	
	public Booking(String userName,	String standName,int numberOfTickets) {
		this.userName = userName;
		this.standName = standName;
		this.numberOfTickets = numberOfTickets;
	}
}


public class iplTicketBooking {
	
	private static Scanner scanner = new Scanner(System.in);
	
	public static void main(String[] args) {
		
		Map <String, Stand> stands = new HashMap<>();
		Queue<User> bookingQ = new ArrayDeque<>();
		Queue<User> priorityBookingQ = new PriorityQueue<>((a,b) -> Integer.compare(b.priority, a.priority));
		List<Booking> bookingHistory = new LinkedList<>();
		
		
		stands.put("I", new Stand("I Stand", 1000) ) ;
		stands.put("J", new Stand("J Stand", 900) ) ;
		stands.put("K", new Stand("K Stand", 800) ) ;
		
		User a = new User("a",1);
		User b = new User("b",4);
		User c = new User("c",3);
		
		priorityBookingQ.add(a);
		priorityBookingQ.add(b);
		priorityBookingQ.add(c);
		
		User e = new User("e",0);
		User f = new User("f",0);
		User g = new User("g",0);
		
		bookingQ.add(e);
		bookingQ.add(f);
		
		
		while(!priorityBookingQ.isEmpty()) {
			User user = priorityBookingQ.poll();
			bookTickets(user,stands,bookingHistory);
		}
		while(!bookingQ.isEmpty()) {
			User user = bookingQ.poll();
			bookTickets(user,stands,bookingHistory);
		}
		
		standStatus(stands);
	}
	
	public static void bookTickets(User user, Map<String,Stand> stands , List<Booking> bookingHistory) {
		
		System.out.println("==============================================");
		System.out.println("Booking for user - "+user.userName);
		
		System.out.print("Enter stand name I/J/K : ");
		String choice = scanner.nextLine().toUpperCase();
		
		Stand selectedStand = stands.get(choice);
		
		if(selectedStand == null) {
			System.out.println("Invalid choice\n");
			return;
		}
		
		System.out.println("Available number of tickets if stand "+ selectedStand.standName+" are "+selectedStand.availableTickets);
		
		System.out.print("Enter number of tickets to be booked : ");
		int noTickets = scanner.nextInt();
		scanner.nextLine();
		
		if(noTickets <= selectedStand.availableTickets) {
			selectedStand.availableTickets -= noTickets;
			bookingHistory.add(new Booking(user.userName, selectedStand.standName, noTickets));
			System.out.println("\nBooking of "+noTickets+ " tickets completed for user "+user.userName +"\n");
		}
		else {
			System.out.println("\nThere are only "+ selectedStand.availableTickets +" tickets available");
		}		
	}
	
	public static void standStatus(Map<String, Stand> stands) {
		
		for(Map.Entry<String, Stand> entry: stands.entrySet()) {
			System.out.println("Stand "+entry.getKey()+" : Tickets "+entry.getValue());
		}
	}
}
