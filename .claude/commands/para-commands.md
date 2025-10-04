 Create bash commands for para.

# Instruction
- Read all files in `_task/`
- Analyze the tasks to find the tasks can be implemented in parallel batches
- Ensure each task file begins with the instruction header: "Use tdd-orchestrator with subtask mode django-pro to implement the feature. Use subtask mode test-automator for fixing tests."
- If three or more tasks can be run in parallel, create a batch of para commands:
- para start <filename without extension max 50 characters> --file <filename with path> --dangerously-skip-permissions
- all other tasks should be handled as sequences. create one implementation instruction for each sequence of one or more tasks:
- Implement the following list of tasks in exact this order:
    - <list of sequencial tasks in their order >
- Group the commands into multiple parallelization respecive sequencial waves. Don't chain the commands
- A single task should have this implelemtation instruction: Implement this task: <filename with path> 
- Output the grouped bash commands in `_task/para-commands.md` as a simple list of batches, follow the template below. Keep it simple, no explanations

# Goal
- **IMPORTANT**: The ultimate goal is to implement as many features as possible in parallel. 
- Slightly overlapping tasks should be considered doable in parallel.
- Highly depended features should be considered as NOT doable in parallel.

# para-commands.md template:
<implementation header>
## epic name
- [ ] wave 1
    batch commead for parallel waves
    OR
    Write exactly this instruction:
    Implement the following list of tasks in exact this order:
    - <list of sequencial tasks in their order >
...
wa- [ ] wave n