Use merge-resolver mode to merge selectde changes from all active maintenance/* branches or the ones given in $ARGUMENT. 
For each branch get the changes in `_reports/` into thze current branch. Fully overwrite any existing content.

CRITICAL EXECUTION RULE:
- Only get changes in `_reports/`
- Overwrite existing files, fully replacing them
