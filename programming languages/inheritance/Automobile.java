package inheritance;

class Vehicle{
    String brand;

    Vehicle(String brand){
        this.brand = brand;
    }
}

class Car extends Vehicle{
    String model;

    Car(String brand, String model){
        super(brand);
        this.model = model;
    }

    void display(){
        System.out.println("Brand: "+ brand + "\nModel: "+model + "\n");
    }
}

public class Automobile{
    public static void main(String[] args){
        Car lambo = new Car("Lamborghini","Hurracan");
        Car buggatti = new Car("Bugatti","Veyron");
        lambo.display();
        buggatti.display();
    }
}
