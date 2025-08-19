package student_management;

import java.sql.*;
import java.util.*;

public class Mark_mnagement {
	
	//Database Connection
	static final String database_url = "jdbc:mysql://localhost:3306/student_db";
    static final String username = "root";
    static final String password = "root";
    private static Scanner scanner = new Scanner(System.in);
    
	public static void main(String[] args) throws ClassNotFoundException, SQLException{
		Class.forName("com.mysql.cj.jdbc.Driver");
		
		Connection con = DriverManager.getConnection(database_url, username, password);
		System.out.println("Connected");
		
		//Menu Driven program to CRUD operations
		while(true) {
			System.out.println("\n1 to Insert student and Marks");
            System.out.println("2 to Update Marks");
            System.out.println("3 to View marks");
            System.out.println("4 to Calculate Percentile");
            System.out.println("5 to Exit");
            System.out.print("Enter choice: ");
            
            int choice = scanner.nextInt();
            
            switch(choice) {
            
            case 1:
            	insertStudentMarks(con);
            	break;
            case 2:
            	updateDetails(con);
            	break;
            case 3:
            	viewMarks(con);
            	break;
            case 4:
            	calculatePercentile(con);
            	break;
            case 5:
            	return;
            default:
            	System.out.println("Invalid choice, choose again!!");
            
            }
		}
	}
	
	//Function to insert Student details and marks into database
	static void insertStudentMarks(Connection con) throws SQLException {
		
		
		//Getting input from user
		//Student info
		System.out.println("Enter student Roll no : ");
		int roll_no = scanner.nextInt();
		scanner.nextLine();
		System.out.println("Enter student name    : ");
		String name = scanner.nextLine();
	
		System.out.println("Enter student class   : ");
		String cls = scanner.nextLine();
		
		//Mark info
		System.out.println("Enter math mark : ");
		float maths = scanner.nextFloat();
	
		System.out.println("Enter dbms mark : ");
		float dbms = scanner.nextFloat();
	
		System.out.println("Enter data structures mark : ");
		float ds = scanner.nextFloat();
	
		System.out.println("Enter networks mark  : ");
		float networks = scanner.nextFloat();
	
		//Query for inserting student and mark
		String studentQuery = "INSERT INTO Students(roll_no, student_name, class) VALUES (?, ?, ?)";
        String marksQuery   = "INSERT INTO Marks(roll_no, maths, dbms, data_structures, networks) VALUES (?, ?, ?, ?, ?)";
        
        //Setting the values for student info and marks
        try (
        PreparedStatement studentStatement = con.prepareStatement(studentQuery);
        PreparedStatement markStatement = con.prepareStatement(marksQuery);
        		)
        {
        	studentStatement.setInt(1, roll_no);
        	studentStatement.setString(2, name);
        	studentStatement.setString(3, cls);
        	studentStatement.executeUpdate();

        	markStatement.setInt(1, roll_no);
        	markStatement.setFloat(2, maths);
        	markStatement.setFloat(3, dbms);
        	markStatement.setFloat(4, ds);
        	markStatement.setFloat(5, networks);
        	markStatement.executeUpdate();

            System.out.println("Student and marks inserted successfully.\n");
        }
        
		
	}
	
	//Function to retrieve mark list for a particular roll number
	static void viewMarks(Connection con) throws SQLException {
		
		System.out.print("Enter roll no to view marks : ");
		int roll_no = scanner.nextInt();
		
		//Sql query to get the marks of given student
		String markListQuery = "SELECT s.roll_no, s.student_name, s.class, m.maths, m.dbms, m.data_structures, m.networks " +
							  "FROM Students s JOIN Marks m ON s.roll_no = m.roll_no WHERE s.roll_no = ?";
		
		PreparedStatement marks = con.prepareStatement(markListQuery);
		marks.setInt(1, roll_no);
		
		ResultSet markSheet = marks.executeQuery();
		
		if(markSheet.next()) {
			System.out.println("Marksheet");
			System.out.println("Student Info \n");
			System.out.println("Roll No : "+ markSheet.getInt("roll_no"));
			System.out.println("Name    : "+ markSheet.getString("student_name"));
			System.out.println("Class   : "+ markSheet.getString("class"));
			System.out.println("\nMarks  \n");
			System.out.println("Maths   : "+ markSheet.getFloat("maths"));
			System.out.println("DBMS    : "+ markSheet.getFloat("dbms"));
			System.out.println("Data Structures : "+ markSheet.getFloat("data_structures"));
			System.out.println("Networks: "+ markSheet.getFloat("networks")+"\n");
			
		}
		else {
			System.out.println("Invalid Roll Number\n");
		}
		
	}
	
	static void updateDetails(Connection con) throws SQLException {
		
		System.out.print("Enter roll number for updating : ");
		int choice = scanner.nextInt();
		System.out.print("Enter new Maths Marks: ");
        float maths = scanner.nextFloat();
        System.out.print("Enter new DBMS Marks: ");
        float dbms = scanner.nextFloat();
        System.out.print("Enter new Data Structures Marks: ");
        float ds = scanner.nextFloat();
        System.out.print("Enter new Networks Marks: ");
        float nw = scanner.nextFloat();
        
        String updateQuery = "UPDATE Marks SET maths = ?, dbms = ?, data_structures = ?, networks = ? WHERE roll_no = ?";
        
        try (PreparedStatement us = con.prepareStatement(updateQuery)){
        	us.setFloat(1, maths);
        	us.setFloat(2, dbms);
        	us.setFloat(3, ds);
        	us.setFloat(4, nw);
        	us.setInt(5, choice);
        	
        	int rows = us.executeUpdate();
        	
        	if(rows > 0) {
        		System.out.println("Marks updated successfuly\n");
        		
        	}
        	else {
        		System.out.println("Roll number not found\n");
        	}
        }
        
	}
	
	static void calculatePercentile(Connection con) throws SQLException {
	    System.out.print("Enter roll number to calculate percentile: ");
	    int roll = scanner.nextInt();

	    //Calculating total marks
	    String studentTotalQuery = "SELECT (maths + dbms + data_structures + networks) AS total FROM Marks WHERE roll_no = ?";
	    PreparedStatement studentTotalps = con.prepareStatement(studentTotalQuery);
	    studentTotalps.setInt(1, roll);
	    ResultSet studentTotalResult = studentTotalps.executeQuery();

	    if (!studentTotalResult.next()) {
	        System.out.println("Roll number not found.\n");
	        return;
	    }

	    float studentTotal = studentTotalResult.getFloat("total");

	    //Getting the highest marks
	    String maxTotalQuery = "SELECT MAX(maths + dbms + data_structures + networks) AS max_total FROM Marks";
	    Statement maxStatement = con.createStatement();
	    ResultSet maxResult = maxStatement.executeQuery(maxTotalQuery);
	    maxResult.next();
	    float maxTotal = maxResult.getFloat("max_total");

	    // Calculating percentile
	    float percentile = (studentTotal / maxTotal) * 100;
	    System.out.println("Percentile of roll number "+ roll+" is "+ percentile);
	}



}
