package concurrency;

public class TicketBooking {
	
	private static final int Total_tasks = 1000;
	private static int currentTask = 1;
	
	public static void main(String[] args) {
		
		for(int i = 1; i<=5 ; i++) {
			Thread machine = new Thread(new Machine());
			machine.start();
		}
	}
	
	private static synchronized int getNextTask() {
		
		if(currentTask > Total_tasks) {
			return -1;
		}
		return currentTask++;
	}
	
	static class Machine implements Runnable{

		
		public void run() {
			while(true) {
				int task = getNextTask();
				if (task == -1) {
					break;
				}
				processTask(task);
			}
			
		}
		
		private void processTask(int taskId) {
			System.out.println(Thread.currentThread().getName() + " is processing task "+ taskId);
			try {
				Thread.sleep(10);
			}
			catch (InterruptedException e) {
				Thread.currentThread().interrupt();
			}
		}
		
	}

}
