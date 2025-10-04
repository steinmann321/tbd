Analyze the TDD test cycles in this Python codebase, evaluating cycle completeness and status. All TDD tests must have proper @pytest.mark.tdd_red, @pytest.mark.tdd_green, @pytest.mark.tdd_refactor markers. Group analysis by business feature/functionality.

**Analysis Focus:**

### TDD Cycle Status by Business Feature
For each business feature/functionality, analyze:
- **Complete Cycles:** Features with full Red → Green → Refactor cycles
- **Incomplete Cycles:** Features missing one or more TDD phases
- **Cycle Progression:** Current status of each feature's TDD development
- **Feature Coverage:** Which business features are being developed using TDD

### Missing TDD Phases per Feature
- **Missing Red (@pytest.mark.tdd_red):** Features implemented without initial failing tests
- **Missing Green (@pytest.mark.tdd_green):** Red tests without corresponding passing implementation tests
- **Missing Refactor (@pytest.mark.tdd_refactor):** Green implementations that haven't been refactored/optimized
- **Abandoned Cycles:** Features with partial TDD cycles that appear stalled

### TDD Process Health
- **Marker Violations:** Tests that should have TDD markers but are missing them (flag as problems)
- **Phase Sequence:** Verify logical progression through Red → Green → Refactor phases
- **Feature Completion Rate:** Percentage of features with complete TDD cycles
- **Cycle Dependencies:** Features waiting on other TDD cycles to complete

### Business Feature Grouping
Organize findings by:
- **Feature Name/Domain:** Group tests by the business functionality they support
- **Cycle Status:** Complete, In Progress (Red/Green/Refactor), Stalled, Missing
- **Development Priority:** Features with active TDD development vs. abandoned cycles
- **Technical Debt:** Features needing TDD cycle completion

### Problems to Flag
- **Missing Required Markers:** Any TDD test without proper phase markers
- **Broken Cycles:** Features with gaps in their TDD progression
- **Stalled Development:** Features with old incomplete TDD cycles
- **Non-TDD Implementation:** Business features developed outside TDD process

**Output Format:**
Provide a feature-centric status report:
1. **Feature TDD Dashboard:** Status of each business feature's TDD cycles
2. **Completion Analysis:** What phases are missing per feature
3. **Process Violations:** Missing markers and broken cycles
4. **Recommendations:** Priority actions to complete TDD cycles

Focus on the business value delivery through proper TDD cycle completion rather than just test mechanics.