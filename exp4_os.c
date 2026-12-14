#include <stdio.h>
#include <semaphore.h>
#include <pthread.h>
#include <unistd.h>



sem_t forks[5] , room;


void *philosopher(void *arg){

    int i = *(int *)arg;

    printf("Philosopher %d is thinking\n", i);

    sem_wait(&room);

    sem_wait(&forks[i]);
    sem_wait(&forks[(i+1)%5]);

    printf("Philosopher %d is eating\n", i);

    sem_post(&forks[i]);
    sem_post(&forks[(i+1)%5]);

    sem_post(&room);

    printf("Philosopher %d finished \n", i);

    return NULL;
}


int main(){

    pthread_t p[5];
    int id[5];

    sem_init(&room , 0 , 5);

    for(int i=0 ; i<5;i++){
        sem_init(&forks[i], 0 ,1);    
    }

    for( int i=0 ;i<5 ;i++){
            id[i] = i;
            pthread_create(&p[i], NULL , philosopher , &id[i]);
    }

    for(int i=0 ; i<5 ;i++){
        pthread_join( p[i], NULL );
    }

    for (int i = 0; i < 5; i++){
        sem_destroy(&forks[i]);
    }
    sem_destroy(&room);

    return 0;
}


// Output:-

// gcc dining.c -o dining -pthread
// ./dining