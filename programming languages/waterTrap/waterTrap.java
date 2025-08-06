package waterTrap;

public class waterTrap {
    public static int trap(int[] heights){
        if(heights.length == 0) return 0;
        int left = 0, right = heights.length - 1;
        int leftmax = heights[left], rightmax = heights[right];
        int water = 0;
        while(left < right){
            if(leftmax<rightmax){
                left ++;
                leftmax = Math.max(leftmax,heights[left]);
                water += leftmax - heights[left];
            }
            else{
                right --;
                rightmax = Math.max(rightmax,heights[right]);
                water += rightmax - heights[right];
            }
        }
        return water;

    }
    public static void main(String[] args){
        int[] heights = {0,1,0,2,1,0,1,3,2,1,2,1};
        int result = trap(heights);
        System.out.println(result);
    }
}
