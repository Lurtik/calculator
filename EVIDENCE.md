# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in "evidence/" and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted "SUBMISSION.txt", outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: 85bd41ef35847a83fd5645e56cd1e677dedec3c6
- Reused lab files, tests and examples: From my lab work: calculator.py, test_calculator.py, check.sh, requirements-dev.txt, pyproject.toml and ./github/workflows/ci.yml. From the supplied student pack: batch_runner.py, batch_calculator.py, Evidence.md
- Feature branch and PR: feature/batch-calculator; PR #7 https://github.com/Lurtik/calculator/pull/7; saved page in evidence/pr-review.pdf; PR #8 https://github.com/Lurtik/calculator/pull/8; saved in evidence/pr-5-review.pdf
- Self-review: Before merging I checked the "File Changes" file and added a comment to the ci.yml file about changing python version from 3.13 to 3.12 to avoid any potential issues. I have checked all the validation in the process_calculation function to ensure that it tests everything needed. I've noticed that variable names "a_text" and "b_text" will not be longer valid when changed to float, so after conversion I changed the names to "a" and "b"
- PR #9: https://github.com/Lurtik/calculator/pull/9 . Evidence: evidence/pr-final-review.pdf.
  I submitted my review before merging, so the review is visible on the page.
- PR #10: it adds the PDF of the PR #9 page. It was needed because the main branch is protected and changes must go through a pull request.

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: R1 (successful calculations), test_batch_calculator.py::test_add_returns_ok_and_sum
- Expected result and actual failure: expected ("OK", 13, "") for add "10" "3"; actual NotImplementedError: Complete process_calculation for the coursework
- Before/fix commits: before 7585e09e46fa4fe46f6c30242225d94a70be431c, fix 6ca351fd3ada94717b19dbc2b372e7f468fb32a7
- Failing/passing local runs: python3 -m pytest -v; failing (1 failed, 5 passed) saved in evidence/local-before.txt; passing (6 passed) saved in evidence/local-after.txt
- Failing/passing CI runs: failing https://github.com/Lurtik/calculator/actions/runs/49033782399 (commit 7585e09), passing https://github.com/Lurtik/calculator/actions/runs/49136210303 (commit 6ca351f); saved in evidence/ci-before.pdf, ci-before-job.pdf, ci-before.txt, ci-after.pdf, ci-after-job.pdf, ci-after.txt
- CI diagnosis: event push; runner GitHub-hosted ubuntu-latest; job tests; failed step "Run the tests" (./check.sh); useful message NotImplementedError ... Process completed with exit code 1
- Cause and implementation fix: The test failed because process_calculation() only contained raise NotImplementedError, so it could not do  any calculations. I removed the exception and added calculation logic by removing whitespaces, converting the operands to numbers, finding the correct operation using dictionary and returning result with OK status

## 3. Repeatable checks and local hook

- Common check script: check.sh in the repository root; invoked as ./check.sh locally and in CI (step "Run the tests" in .github/workflows/ci.yml)
- Prerequisites and hook installation: Python 3.12 and pytest (pip install -r requirements-dev.txt); hook enabled with chmod +x hooks/pre-commit and git config core.hooksPath hooks (full instructions in README.md)
- Blocked commit attempt: base commit ab015156a886779805bf9fd790772fedeefd5d59; test_unknown_operation was failing (KeyError: 'car'), staged change test_batch_calculator.py; no new commit created; saved in evidence/hook-blocked-base.txt, hook-blocked-status.txt, hook-blocked-commit.txt
- Permitted commit after the fix: tests passed (7 passed), new commit 99b67d51e719721c82dfb206076fc8d9d79775ad; saved in evidence/hook-allowed-commit.txt and hook-allowed-hash.txt
- Hook limitations and independent CI checks: hook checks tests before committing, so errors are found. A developer can use git commit --no-verify to skip the hook. CI runs automatically on GitHub after every push, independently of local hooks

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: python3 batch_runner.py data/noramal.csv results.csv data/mixed.csv mixed-results.csv; output in evidence/mixed-summary.txt, evidence/mixed-errors.txt
- Container build/run commands and image tag: docker build -t calculator:local . ; tag calculator:local; output in evidence/container-mixed-summary.txt, evidence/container-mixed-errors.txt
- Input/output transfer: the data/ folder is mounted in the container in read-only mode, to the directory /app/data, so the results remains on the host one the container stops running, Mounting is needed so when the container has finished running, it saves the result on the computer
- Mixed-run interpretation: "Process 8 records: 4 succeeded, 4 failed.", record 2 "divide,9,0" gave DIVISION_BY_ZERO error, record 3 still gave 20.0 meaning that the program catches division by zero, a bad record does not stop the batch
- Python version and Docker environment: Python 3.12.3, image python:3.12-slim, docker is an imulation of o podman. An immage is a template built from Dockerfile, container is a running instance of that image. FROM selects the base image, WORKDIR sets the directory, COPY copies files into working directory, CMD defines default commmand
## 5. Container checks in CI during development

- Checked-out source commit and CI run: 2d82520d652c96b6c30d0c71f2938a848522aecd https://github.com/Lurtik/calculator/actions/runs/49633005548, evidence/ci-smoke-pass.pdf, ci-smoke-pass.txt
- Test gate, image build and smoke-test outcomes: tests 16 passed; image calculator:ci built; smoke batch "4 succeeded, 1 failed"; comparison "All rows match!"
- Smoke fixture and expected-output check: smoke/input.csv, smoke/expected.csv, smoke/compare.py. compare,py compares the contents of both smoke files .Wrong expected file on branch test/smoke-fail made the comparison step fail: https://github.com/Lurtik/calculator/actions/runs/49835099502/job/153553246349 evidence/ci-smoke-fail.pdf, ci-smoke-fail.txt
- Failure handling: the built process of a Docker image checks the tests and stops if any of them fail

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in "SUBMISSION.txt" after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.

Clean clone of https://github.com/Lurtik/calculator.git, commit 9948360494bebbc45dd289d1cef142d26813d6d5.
Folder: ~/h-drive/clean-check/calculator.

- Tests: 16 passed and QUALITY GATE PASSED. Evidence: evidence/clean-clone-tests.txt
- Batch: normal.csv 6 succeeded, 0 failed, mixed.csv [4 succeeded, 4 failed. Evidence: evidence/clean-clone-batch.txt
- Docker: image built and the container run on the smoke input: 4 succeeded, 1 failed . Evidence: evidence/clean-clone-docker.txt
- Smoke check: All rows match! Evidence: evidence/clean-clone-smoke.txt

Finding: python -m pip does not work in the lab virtual environment because pytest is already installed there. I fixed it in README by adding a note that the pip step is only needed on other machines.
