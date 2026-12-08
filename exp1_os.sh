#!/bin/bash

file="address.txt"

while true
do 
    echo "1. Create"
    echo "2. View"
    echo "3. Insert"
    echo "4. Delete"
    echo "5. Update"
    echo "6. Exit"

    echo "Enter :"
    read ch

    if [ "$ch" -eq 1 ] ;then
        touch $file
        echo "FilE CREATED"
    
    elif [ "$ch" -eq 2 ] ;then
        cat $file
        
    elif [ "$ch" -eq 3 ] ;then 
        echo "Enter name | phone :"
        read name phone

        echo "$name | $phone" >> $file
        
    elif [ "$ch" -eq 4 ] ;then
        echo "Enter name to delete:"
        read name

        grep -v "^$name" $file > temp
        mv temp $file
        echo "deleted"

    elif [ "$ch" -eq 5 ] ;then
        echo "Echo name to update:"
        read name

        grep -v "^$name" $file > temp
        mv temp $file

        echo "Enter new name | phone:"
        read n_name n_phone

        echo "$n_name | $n_phone" >> $file
        echo "updated"
    
    elif [ "$ch" -eq 6 ] ;then
        break
    
    else
        echo "Invalid choice"
    
    fi
done
