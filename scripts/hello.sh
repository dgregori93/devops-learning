#!/bin/bash

echo "Wie heißt du?"
read NAME

if [ "$NAME" = "Dennis" ]; then
	echo "Willkommen zurück, Dennis!"
else
	echo "Hallo $NAME, schön dich kennenzulernen!"
fi
