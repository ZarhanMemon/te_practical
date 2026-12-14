#include <stdio.h>
#include <pthread.h>
#include <semaphore.h>
#include <unistd.h>


int buffer[5];

int head = 0, tail = 0;

sem_t empty , full ;
pthread_mutex_t mutex;


void *producer( void *arg){

    int i;

    for(i=0 ; i<5 ; i++){

        sem_wait(&empty);

        pthread_mutex_lock(&mutex);

        buffer[head] = i;
        printf("Producer added item : %d \n", buffer[head]);
        head = (head+1)%5;

        pthread_mutex_unlock(&mutex);

        sem_post(&full);
       
    }

    return NULL;
}


void *consumer(void *arg){


    for ( int i = 0 ; i < 5 ;i++){

        sem_wait(&full);

        pthread_mutex_lock(&mutex);

        int item = buffer[tail];
        printf("Consumer deleted item: %d \n", item);
        tail = (tail + 1) %5;

        pthread_mutex_unlock(&mutex);

        sem_post(&empty);

    }
    return NULL;
}

int main(){

    pthread_t p , c;

    sem_init(&empty , 0 ,5);
    sem_init(&full , 0 ,0);
    pthread_mutex_init(&mutex , NULL);

    pthread_create(&p , NULL , producer ,NULL);
    pthread_create(&c ,NULL , consumer ,NULL);

    pthread_join(p , NULL);
    pthread_join(c, NULL);

    sem_destroy(&empty);
    sem_destroy(&full );
    pthread_mutex_destroy(&mutex);


    return 0;
}


//RUN:-
//gcc exp3_os.c -o exp3_os -pthread
// ./exp3_os