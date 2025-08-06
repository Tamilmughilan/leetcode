package OOPS;

class Car{
    String brand;
    String model;
    int year;

    Car(String brand, String model, int year){
        this.brand = brand;
        this.model = model;
        this.year = year;
    }

    void display(){
        System.out.println("Car: "+ brand +"\nModel: "+model+"\nYear: "+year);
    }

    void start(){
        System.out.println(brand+" "+model+" is starting...");
    }
}

public class Main {
    public static void main(String[] args){
        Car lambo = new Car("Lamborghini","Avendator",2010);
        Car toyota = new Car("Toyota","Supra mk4",2008);
        toyota.display();
        lambo.display();
        toyota.start();
        lambo.start();
    }
}
