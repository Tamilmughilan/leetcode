package twosum;
import java.util.HashMap;

public class twosum {
    public static int[] twoSum(int[] nums,int target){
        HashMap<Integer, Integer> map = new HashMap<>();
        for(int i = 0; i < nums.length; i++){
            int complement = target - nums[i];
            if(map.containsKey(complement)){
                return new int[]{map.get(complement),i};
            }
            map.put(nums[i],i);
        }
        return new int[]{};
    }

    public static void main(String[] args){
        int[] nums = {2,89,29,42,50};
        int target = 92;
        int[] result = twoSum(nums, target);
        for(int i : result){
            System.out.println(i+" ");
        }
    }
}
