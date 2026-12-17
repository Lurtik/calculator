# Calculator with batch CSV processing
## Description
The programme is a calculator that reads a CSV file in order to calculate each row and write the result to an output CSV file. The programme writes to the output file only if the operation is known; if the operation is unknown, it logs an error and continues to calculate the subsequent rows. The repository also contains tests, a pre-commit hook, CI, a Docker image and a smoke test
## Acceptance criteria
The programme supports four operations addition, subtraction, multiplication and division. If there's division by zero, the programme writes the error code DIVISION_BY_ZERO. If unknown operation, the programme writes the error code UNKNOWN_OPERATION. If number isn't valid, the programme writes the error code INVALID_NUMBER. If there are spaces in the values, the programme trims them off and continues to run. A bad row gets the status ERROR and one of these codes "UNKNOWN_OPERATION", "DIVISION_BY_ZERO", "INVALID_NUMBER", and the programme continues with the next rows. The output file contains row,status,result,error_code. ./check.sh runs the tests and prints QUALITY GATE PASSED if all tests pass. CI runs the same check and shows a green check if everything passes.
## Requirements
Python 3.12.3
pytest 9.1.1
Podman 4.9.3
python:3.12-slim
source /opt/python-venv/sccm-4910/bin/activate
## Setup and commands
source /opt/python-venv/sccm-4910/bin/activate
python -m pip install -r requirements-dev.txt
./check.sh
chmod +x hooks/pre-commit
git config core.hooksPath hooks
python batch_runner.py data/normal.csv results.csv
python batch_runner.py data/mixed.csv mixed-results.csv
docker build -t calculator:local .
## Release notes
Added 11 new tests for batch processing
Added batch processing of calculations from csv file
Added pre-commit hook that runs check.sh before each commit
Added a github action ci.yml workflow 
Added a Docker image based on python 3.12
Added a smoke check that compares output with smoke/expected.csv
## Reused material
calculator.py from lab sessions
## AI use declaration
I used an AI assistant Claude to explain concepts and help with errors
I wrote all the code, tests, scripts, hook, Dockerfile, workflow, README and reflection
The AI did not write the assessed code
I used a translator for English text

## Setup and commands

### Setup
On the lab machine pytest is already installed in the virtual environment, so the pip step is only needed on other machines.

```
source /opt/python-venv/sccm-4910/bin/activate
python -m pip install -r requirements-dev.txt
```

### Run the tests

```
./check.sh
```

### Enable the pre-commit hook

```
chmod +x hooks/pre-commit
git config core.hooksPath hooks
```

### Run a batch

```
python batch_runner.py data/normal.csv results.csv
python batch_runner.py data/mixed.csv mixed-results.csv
```

### Build the Docker image

```
docker build -t calculator:local .
```

### Run in the container

```
mkdir -p out
docker run --rm -v "$PWD/smoke:/app/smoke:ro,Z" -v "$PWD/out:/app/out:Z" calculator:local python batch_runner.py smoke/input.csv out/smoke-results.csv
```

### Smoke check

```
python smoke/compare.py out/smoke-results.csv smoke/expected.csv
```