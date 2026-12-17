## What I built and what I learned
I started with a calculator we built during the Infolab sessions, which already had four functions: it could add, subtract, multiply and divide. The coursework required batch processing of CSV files, tests, a hook, CI, Docker, evidence, a README and reflection. From the work completed in the lab sessions, I took the code and Git history, workflow examples, as well as the REQUIREMENTS.md file. Then I wrote the process_calculation function, tests, ci.yml, Dockerfile and smoke tests. The most difficult part for me was figuring out what needed to be done and in what order.
## What went wrong and how I fixed it
I wrote all the tests, after which I realised there was a placeholder in the process_calculation function that was raising a NotImplementedError, so the tests failed as expected. I made a mistake, isdigit() does not support negative numbers or numbers with a decimal point, I fixed this using a try-except block.
## What the tools gave me
I wrote a hook that runs ./check.sh before every commit. To get the hook working, I used the following commands: "chmod +x hooks/pre-commit" and "git config core.hooksPath hooks". To test my hook, I made a commit with a failing test, and the hook stopped it; the broken code does not make it into the Git history. After fixing the tests, the commit went through. The hook works locally and before the commit, whilst CI runs on the server after the push.
## What I built and what I learned
I ran the programme on two files: normal.csv and mixed.csv. normal.csv contains 6 rows, all with an "OK" status. mixed.csv contains 8 records, half of which are "OK" and half "ERROR". An invalid row is written to the output file along with its status and error code; the programme itself does not crash and proceeds to the next operation. I realised that invalid input data should not cause the whole programme to crash.
## What went wrong and how I fixed it
I wanted to run the programme in a container. I built the image using the command docker build -t calculator:local, but when I typed it in, I forgot the full stop. Then I started the container, and an Exec format error appeared because the arguments following the image name had overridden the CMD and the system was trying to run the file as a programme. I fixed this by adding python batch_runner.py after the image name.
## What the tools gave me
CI runs for every pull and push request; it builds an image, runs it in a container and compares the results. For the smoke test, I created two files: smoke/input.csv, smoke/expected.csv and smoke/compare.py. To check that the smoke test actually works, I created test/smoke-fail, where the results were deliberately incorrect; the CI failed the comparison with the message "Difference in row 2, field "result"".
## What went wrong and how I fixed it
I merged two pull requests before submitting the review, so the review was pending at the time of the merge.
I recorded this honestly in EVIDENCE.md and added the review summary after the merge; next time I will review before merging.
## What I would do differently
I would submit a review before merging; I would make a note of the commands and output as I went along so I wouldn’t have to try to remember them at the end; I would have set up CI and Docker earlier and wouldn’t have left it until the last minute.
## Use of AI 
I used an AI assistant Claude to explain concepts and help with errors
I wrote all the code, tests, scripts, hook, Dockerfile, workflow, README and reflection
The AI did not write the assessed code
I used the translator "DeepL" for English text
I used ./check.sh, CI, running tests on the files to check that everything was working