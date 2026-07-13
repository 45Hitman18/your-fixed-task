#!/bin/bash
mkdir -p /logs/verifier

# Run pytest and output the test report in CTRF format to /logs/verifier/ctrf.json
pytest /tests/test_outputs.py --ctrf /logs/verifier/ctrf.json -rA

if [ $? -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
