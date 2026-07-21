#!/bin/bash

# pytest and pytest-json-ctrf are baked into the environment image
pytest /tests/test_outputs.py -rA --ctrf /app/ctrf.json

if [ $? -eq 0 ]; then
  echo -n 1.0 > /app/reward.txt
else
  echo -n 0.0 > /app/reward.txt
fi
