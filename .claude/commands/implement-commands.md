 Create implementation sequences

# Instruction
- Read all files in `_task/`
- Group them into sequencial implementable waves
- Write exactly this instrcution:
    Implement the following list of tasks in exact this order using the appropriate agent:
    - <list of sequencial tasks in their order >
    Run all tests after implementation until the full test suite is green again
- Output the grouped commands in `_task/implement-commands.md` as a simple list. Keep it simple, no explanations

# para-commands.md template:
<implementation header>
## epic name
- [ ] wave 1
    Implement the following list of tasks in exact this order:
    - <list of sequencial tasks in their order >
    Run all tests after implementation until the full test suite is green again
- [ ] wave 2
....