Break down the given requirements document into epics and atomic tasks optimized for parallel development.

CONTEXT:
- Review project context in _product/ folder
- Reference existing requirements in _requirements/ folder
- Analyze existing functionality and codebase capabilities
- Input: Requirements document to decompose

TASK:
Decompose requirements into epics and tasks with maximum parallelization potential.

OUTPUT FORMAT:
- Structure: `_task/<epic number>-<short epic name>/<feature number>-<short feature name>.md`
- Each task file contains: Title, Description, Acceptance Criteria, Dependencies (with exact task file names), Estimated Effort, Prerequisites, Existing Components Used

GUIDELINES:
- Create atomic tasks that can be implemented independently
- Maximize parallel development opportunities
- Maintain full functional scope - no feature reduction
- Define explicit dependencies with task file names (e.g., "Depends on: _task/01-auth/02-login-validation.md")
- **CRITICAL: Consider existing functionality - don't duplicate what already exists**
- Identify which existing components/services can be reused or extended
- Group related tasks into logical epics
- Ensure tasks have clear, testable outcomes
- Consider technical dependencies (APIs, databases, UI components)
- Balance task granularity: small enough for parallelization, large enough to be meaningful

REQUIREMENTS FOCUS:
- Stay at requirements level - describe WHAT needs to be built
- NO code examples or implementation details
- Include technical constraints/specifications only when non-obvious
- Focus on functional behavior, data requirements, and integration points
- Define clear inputs, outputs, and business rules
- **Specify how new functionality integrates with existing systems**

EPIC CRITERIA:
- Represent major functional areas or user workflows
- Contain 3-8 related tasks
- Have clear business value
- Can be delivered incrementally

Requirements document: [INSERT_REQUIREMENTS_DOCUMENT_PATH]