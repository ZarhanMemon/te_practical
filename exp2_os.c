#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>
#include <stdlib.h>


int main(){

    int a[10] , n ,i ,j , temp;


    printf("Enter number of elements:");
    scanf("%d" , &n);

    printf("Enter elements in a[10]:");
    for (i=0 ; i< n ; i++){
        scanf("%d", &a[i]);
    }

    

    if ( fork() == 0){

        //Child process- getpid() -> get current process id
        
        
        // sleep(10);   -> Orphan process
        

        for ( i=0 ; i<n-1 ; i++){         // Ascen Sort
            for (j=0 ; j< n-i-1 ; j++){
                if ( a[j] > a[j+1]){
                    temp = a[j];
                    a[j] = a[j+1];
                    a[j+1] = temp;
                }
            }
        }

        printf("Child sorted: ");
        for( i=0 ; i<n ;i++){
            printf("%d" , a[i]);
            
            printf("\n");
        };
        
        // exit(0);   -> Zombie process
        
    }
    else{

        //Parent process- getppid() -> get parent process id


        // sleep(10);   -> zombie process


        for(i=0;i<n-1;i++){         // Desc Sort
            for(j=0;j<n-1-i;j++){
                if ( a[j] < a[j+1]){
                  temp = a[j];
                  a[j] = a[j+1];
                  a[j+1] = temp;
                }
            }
        }

        printf("Parent sorted: ");
        for ( i=0 ; i<n ;i++){
            printf("%d" , a[i]);
            printf("\n");
        }
        
        // exit(0);   -> Orphan process
        
    }

    return 0;
}

// run
// gcc exp2_os.c -o exp2_os
// ./exp2_os
