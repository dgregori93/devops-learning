#!/bin/bash

COUNTER=1

while [ $COUNTER -le 5 ]
do
    echo "Aktueller Durchlauf: $COUNTER"
    ((COUNTER++))
done
