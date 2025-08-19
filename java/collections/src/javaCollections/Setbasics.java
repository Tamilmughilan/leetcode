package javaCollections;
import java.util.*;

public class Setbasics {
	public static void main(String[] args) {
		//No duplicates
		//o/p order is different from i/p
		HashSet<String> hset = new HashSet<>();
		//o/p order is same as i/p
		LinkedHashSet<String> lset = new LinkedHashSet<>();
		//Uses red black tree to sort the values
		TreeSet<String> tset = new TreeSet<>();
		
		hset.add("a");
		hset.add("b");
		hset.add("c");
		hset.add("d");
		
		lset.add("a");
		lset.add("b");
		
		tset.add("a");
		tset.add("b");
		
		Iterator<String> hit = hset.iterator();
		Iterator<String> lit = lset.iterator();
		Iterator<String> trit = tset.iterator();
		
		while(hit.hasNext()) {
			System.out.println(hit.next());
		}
		while(lit.hasNext()) {
			System.out.println(lit.next());
		}
		while(trit.hasNext()) {
			System.out.println(trit.next());
		}

	}

}
