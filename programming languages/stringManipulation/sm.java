package stringManipulation;

public class sm {
    public static void main(String[] args) {
        String s = "Adidas";
        StringBuilder sb = new StringBuilder(s);
        sb.setCharAt(1, 'b');
        sb.setCharAt(3,'b');
        s = sb.toString();
        System.out.println(s);
    }

}
