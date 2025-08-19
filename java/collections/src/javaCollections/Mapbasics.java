package javaCollections;
import java.util.*;

public class Mapbasics {
	public static void main(String args[]) {
		//Does not maintain insertion order
		Map<Integer, String> hmap = new HashMap<>();
		//Uses red black tree to sort the inputs
		Map<Integer, String> tmap = new TreeMap<>();
		//Maintains the insertion order
		Map<Integer,String> lmap = new LinkedHashMap<>();
		
		//Hashtable - synchronized - one thread at a time and doesn't allow null keys, values
		Hashtable<String,String> htable = new Hashtable<String, String>();
		
		htable.put("k1","V1");
		
		System.out.println("\nHashtable Iteration\n");
		
		hmap.put(102, "b");
		hmap.put(101, "a");
		hmap.put(103, "c");
		
		tmap.putAll(hmap);
		lmap.putAll(hmap);
		
		System.out.println("HashMap		:");
        printMap(hmap);

        System.out.println("\nTreeMap	:");
        printMap(tmap);

        System.out.println("\nLinkedHashMap	:");
        printMap(lmap);
	}
	
	public static void printMap(Map<Integer,String> map) {
		
		for(Map.Entry<Integer, String> entry:map.entrySet()) {
			System.out.println(entry.getKey() +" -> "+entry.getValue());
		}
	}
	
	

}
