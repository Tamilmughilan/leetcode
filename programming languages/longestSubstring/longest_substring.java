package longestSubstring;
import java.util.HashMap;

public class longest_substring {
    public static int lengthLongestSs(String s){
        HashMap<Character,Integer> map = new HashMap<>();
        int maxLen = 0, start = 0;
        for(int i = 0; i < s.length(); i++){
            char ch = s.charAt(i);
            if(map.containsKey(ch) && start <= map.get(ch)){
                start = map.get(ch) + 1;
            }
            maxLen = Math.max(maxLen,i-start+1);
            map.put(ch,i);
        }
        return maxLen;
    }
    public static void main(String[] args){
        String s = "abcabcbb";
        int result = lengthLongestSs(s);
        System.out.println(result);
    }
}
