#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <fcntl.h>
#include <string.h>
#include <errno.h>
#include <sys/stat.h>
#include <sys/time.h>
#include <sys/resource.h>

int main() {
    int num;
    char buffer[100];
    int fileDescriptor = -1; // Initialize fileDescriptor to -1
    char *file = "a.txt";

    while (1) {
        printf("\nMenu:\n");
        printf("1. fork()\n");
        printf("2. exit()\n");
        printf("3. getpid()\n");
        printf("4. getppid()\n");
        printf("5. sleep()\n");
        printf("6. setpriority()\n");
        printf("7. wait()\n");
        printf("8. open()\n");
        printf("9. read()\n");
        printf("10. write()\n");
        printf("11. close()\n");
        printf("12. chmod()\n");
        printf("13. Exit\n");
        printf("Enter your choice: ");
        scanf("%d", &num);

        switch (num) {
            case 1: {
                pid_t pid = fork();
                if (pid < 0) {
                    perror("fork() failed");
                } else if (pid == 0) {
                    printf("Child process created with PID: %d\n", getpid());
                    exit(0);
                } else {
                    printf("Parent process with PID: %d\n", getpid());
                }
                break;
            }
            case 2: {
                exit(0); // Exit the program
                break;
            }
            case 3: {
                printf("Process ID: %d\n", getpid());
                break;
            }
            case 4: {
                printf("Parent process ID: %d\n", getppid());
                break;
            }
            case 5: {
                sleep(5);
                printf("Process slept for 5 seconds\n");
                break;
            }
            case 6: {
                int priority;
                printf("Enter a priority value (lower value means higher priority): ");
                scanf("%d", &priority);
                if (setpriority(PRIO_PROCESS, 0, priority) == -1) {
                    perror("setpriority() failed");
                } else {
                    printf("Priority set to %d\n", priority);
                }
                break;
            }
            case 7: {
                int status;
                pid_t pid = wait(&status);
                if (pid == -1) {
                    perror("wait() failed");
                } else {
                    printf("Child process with PID: %d exited with status: %d\n", pid, status);
                }
                break;
            }
            case 8: {
                fileDescriptor = open(file, O_RDWR); // Opening file with read and write permissions
                if (fileDescriptor == -1) {
                    perror("open() failed");
                } else {
                    printf("File opened with file descriptor: %d\n", fileDescriptor);
                }
                break;
            }
            case 9: {
                if (fileDescriptor == -1) {
                    printf("File is not open. Please open the file first.\n");
                } else {
                    int bytesRead = read(fileDescriptor, buffer, sizeof(buffer) - 1); // Read 1 less to leave room for null terminator
                    if (bytesRead == -1) {
                        perror("read() failed");
                    } else {
                        buffer[bytesRead] = '\0'; // Null-terminate the string
                        printf("Read %d bytes: %s\n", bytesRead, buffer);
                    }
                }
                break;
            }
            case 10: {
                if (fileDescriptor == -1) {
                    printf("File is not open. Please open the file first.\n");
                } else {
                    char message[] = "Hello, world!";
                    int bytesWritten = write(fileDescriptor, message, strlen(message));
                    if (bytesWritten == -1) {
                        perror("write() failed");
                    } else {
                        printf("Wrote %d bytes\n", bytesWritten);
                    }
                }
                break;
            }
            case 11: {
                if (fileDescriptor != -1) {
                    close(fileDescriptor);
                    printf("File closed\n");
                    fileDescriptor = -1; // Reset fileDescriptor after closing
                } else {
                    printf("No file is open\n");
                }
                break;
            }
            case 12: {
                int permissions = S_IRUSR | S_IWUSR | S_IRGRP;  // Set read/write for owner, read for group
                if (chmod(file, permissions) == -1) {
                    perror("chmod() failed");
                } else {
                    printf("Permissions changed\n");
                }
                break;
            }
            case 13: {
                printf("Exiting\n");
                return 0;
            }
            default: {
                printf("Invalid choice\n");
            }
        }
    }

    return 0;
}

