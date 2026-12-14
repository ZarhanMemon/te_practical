#include <stdio.h>
#include <unistd.h>
#include <string.h>
#include <sys/wait.h>


int main(){

    int p1[2] ,p2[2];
    char file[50] , data[200];

    FILE *fp;

    pipe(p1);
    pipe(p2);

    if( fork() == 0){

        close(p1[1]);
        close(p2[0]);

        read(p1[0] , file , sizeof(file));

        fp = fopen(file , "r");

        if ( fp != NULL){

            fread( data , 1 , sizeof(data)-1 , fp);
            fclose(fp);
            printf("Chile read file.\n");
        }
        else{
                strcpy(data , "File not found");
        }

        write( p2[1] , data , strlen(data)+1);

    }
    else{

        close(p1[0]);
        close(p2[1]);

        printf("Enter file name: ");
        scanf("%46s" , file);

        write(p1[1] , file , sizeof(file));

        read(p2[0] , data , sizeof(data));
        printf("\n File content : \n %s \n" , data);

        wait(NULL);
    }

    return 0;
}