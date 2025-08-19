package oops;
import java.util.*;

/* 
 Task 2 - OOPS concepts
 1. Interface
 2. Abstraction
 3. Encapsulation
 4. Polymorphism
 */


//Interface implementaion 
interface Rideable {
	void ride();
}

//Abstract class for all types of vehicles
abstract class Vehicle implements Rideable{
	protected String brand;
	protected String model;
	protected String fuel;
	protected String registration;
	
	public Vehicle(String brand, String model, String fuel,String registration) {
		this.brand = brand;
		this.model = model;
		this.fuel = fuel;
		this.registration = registration;
	}
	
	public abstract void startEngine();
	
	public abstract void stopEngine();
	
	public String getRegistration() {
		return brand + " " + model + registration;
	}
	
	public String getSpecs() {
		return "Brand		: " + brand + "\nModel		: " + model + "\nFuel		: " + fuel + "\nRegistration	: "+ registration;
	}
}

//Implementing abstract class
class Car extends Vehicle{
	private int cylinders;
	
	public Car(String brand, String model, String fuel, String registration, int cylinders) {
		super(brand, model, fuel, registration);
		this.cylinders = cylinders;
	}
	
	@Override
	public void startEngine() {
		System.out.println("Car :\n"+ getSpecs() + " engine started");
	}
	
	@Override
	public void stopEngine() {
		System.out.println("Car :\n"+ getSpecs() + " engine stopped");
	}
	
	public void ride() {
		System.out.println("Car :\n" + getSpecs()+ "\n with " +cylinders+ " cylinders is being driven\n" );
	}
}


class Bike extends Vehicle{
	private double cc;
	
	public Bike(String brand, String model, String fuel, String registration, double cc) {
		super(brand, model, fuel, registration);
		this.cc = cc;
	}
	
	//Dynamic Polymorphism - Same method name behaves differently during run time
	@Override
	public void startEngine() {
		System.out.println("Bike :\n"+ getSpecs() + " engine started");
	}
	
	@Override
	public void stopEngine() {
		System.out.println("Bike :\n"+ getSpecs() + " engine stopped");
	}
	
	public void ride() {
		System.out.println("Bike :\n" + getSpecs()+ "\n with " +cc+ " cc is being driven\n" );
	}
}

public class Garage {
	
	private List<Vehicle> vehicles;
	private static int totalVehicles = 0;
	
	public Garage() {
		vehicles = new ArrayList<>();
	}
	
	public void addVehicle(Vehicle v) {
		vehicles.add(v);
		totalVehicles++;
		System.out.println(v.getSpecs()+ "\nAdded to garage\n");
	}
	
	//Overloading - during runtime
	public void addVehicle(String brand, String model, String fuel, String registration, int cylinders) {
		Car car = new Car(brand,model,fuel,registration,cylinders);
		
		addVehicle(car);
	}
	
	public void addVehicle(String brand, String model, String fuel, String registration, double cc) {
		Bike bike = new Bike(brand,model,fuel,registration,cc);

		addVehicle(bike);
	}
	
	public void removeVehicle(String regno) {
		Vehicle toRemove = null;
		for(Vehicle v:vehicles) {
			if(v.registration.equals(regno)) {
				toRemove = v;
				break;
			}
		}
		if(toRemove != null) {
			vehicles.remove(toRemove);
			totalVehicles--;
			System.out.println("\nVehicle Removed : \n"+ toRemove.getSpecs());
		}
		else {
			System.out.println("\nVehicle with "+regno+ " is not there in the garage\n");
		}
		
	}
	
	public void displayGarage() {
		System.out.println("\nGarage\n");
		for(Vehicle v: vehicles) {
			System.out.println(v.getSpecs());
			System.out.println();
		}
	
	}
	
	public void getTotalVehicles() {
		System.out.println("Total Vehicles : "+totalVehicles );
		System.out.println();
	}
	
	public void rideAllVehicles() {
		for(Vehicle v:vehicles) {
			v.ride();
			System.out.println();
		}
	}
	
	public static void main(String[] args) {
		
		//Driver code
		Garage garage = new Garage();
		
		//Creating objects
		Car jeep = new Car("JEEP", "Compass","Diesel","TN12AK0581",4);
		Car polo = new Car("VOLKSWAGEN", "Polo","Petrol","TN10AM6211",3);
		
		Bike triumph = new Bike("TRIUMPH", "Daytona", "Petrol", "TN12X4744", 675.5);
		Bike ather = new Bike("ATHER", "450x", "Electric", "TN12X4844", 40.0);
		
		
		
		garage.addVehicle(jeep);
		garage.addVehicle("VOLKSWAGEN", "Polo","Petrol","TN10AM6211",3);
		garage.displayGarage();
		garage.getTotalVehicles();
		garage.rideAllVehicles();
		
		garage.addVehicle(triumph);
		garage.addVehicle("ATHER", "450x", "Electric", "TN12X4844", 40.0);
		garage.removeVehicle("TN12AK0581");
		
		garage.displayGarage();
		garage.getTotalVehicles();
		
		
	
	}
	

}

	

