package binary_search;
import java.util.Arrays;

public class Main{
    public static int search(int[] nums, int target){
        int low = 0;
        int high = nums.length - 1;

        while(low<=high){
            int mid = (low+high)/2;

            if(nums[mid] == target){
                return mid;
            }else if(nums[mid] > target){
                high = mid-1;
            }else{
                low = mid+1;
            }
        }
        return -1;
    }
    
    public static void main(String[] args){
        int[] arr = {432,35,3,123,53,345,23,65,78,98};
        int target = 123;

        Arrays.sort(arr);

        int result = search(arr,target);

        if(result != -1){
            System.out.println("Target "+target+" is found at index "+result);
        }else{
            System.out.println("Target "+target+" is not found in the array");
        }
    }
}
