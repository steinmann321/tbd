Use merge-resolver mode to merge all active para/* branches or the ones given in $ARGUMENT. 

ATTENTION: branches prefixed with `maintenance` are to be IGNORED

Loop over each active para branch:
- Before each merge, run all tests on the target branch to ensure a fully working target codebase. Fix failing tests with mode test-automator.
- Then do the actual merge in mode merge-resolver 
- After each succesful merge use mode test-automator to run all tests and fix failures.
- After succesful merge ad run the affected tests.
- On success mark the corresponding task as completed in `_task/progress.md`
- ON failure use test-automator mode to fix the tests
- Repeat with next para branch

IMPORTANT: Always make sure to merge on a clean baseline: All tests MUST be running green, especially directly before a merge.

