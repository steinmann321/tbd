# Project KPI Report Generator

Generate a comprehensive, CEO-ready KPI report for the Slotr hybrid Match-3/Slots game project. Output in markdown format optimized for executive briefing.

- Output file: `_reports/project-kpi.md`. Fully remove existing analysis on startup WITHOUT reading it to avoid biasing.
- Directory `_task` contains ongoing work. Feature defined here might be incomplete.

## Analysis Requirements

### 1. Code Quality Metrics
Run and analyze:
- **Cyclomatic Complexity**: `radon cc . -a -s` (average complexity across codebase)
- **Maintainability Index**: `radon mi . -s` (A=highest, F=lowest maintainability)
- **Raw Metrics**: `radon raw . -s` (LOC, LLOC, comments ratio)
- **Test Coverage**: Extract from pytest output or coverage reports
- **Code Health Score**: Derive from complexity + maintainability + coverage

### 2. Feature Completeness
Compare against task files (_task/**):
- **Match-3 Implementation**: Board, moves, boosters, objectives (%)
- **Slots Implementation**: Reels, paylines, wilds/scatters, hold-respin, animations (%)
- **Core Systems**: RNG, services, inventory (%)
- **Infrastructure**: API endpoints, stores, routing (%)

### 3. Technical Health
- **Architecture Compliance**: Service layer adoption, TDD coverage, Django best practices
- **Test Suite Performance**: Execution time (parallel vs sequential), flakiness rate
- **Database State**: Migration health, fixture coverage
- **Frontend Readiness**: Vue migration progress (Match-3 vs Slots)

### 4. Deployment Readiness
- **API Completeness**: Endpoint coverage, error handling, logging
- **Performance Benchmarks**: Response times, test execution speed
- **Frontend Integration**: API connectivity, state management

## Output Format

```markdown
# Slotr Project KPI Report
**Report Date**: [current date]
**Sprint/Milestone**: [infer from git commits or task progress]

---

## Executive Summary
[2-3 sentences on overall project health: Green/Yellow/Red status with key blockers or wins]

---

## 🎯 Feature Delivery

| Component | Completion | Status | Notes |
|-----------|------------|--------|-------|
| Match-3 Core | X% | 🟢/🟡/🔴 | [key gaps] |
| Slots Engine | X% | 🟢/🟡/🔴 | [key gaps] |
| Core Systems | X% | 🟢/🟡/🔴 | [key gaps] |
| Infrastructure | X% | 🟢/🟡/🔴 | [key gaps] |

**Overall Feature Completeness**: X%

---

## 📊 Code Quality

| Metric | Value | Target | Status |
|--------|-------|--------|--------|
| Avg Complexity | X.X | <5.0 | 🟢/🟡/🔴 |
| Maintainability | A-F | A-B | 🟢/🟡/🔴 |
| Test Coverage | X% | ≥80% | 🟢/🟡/🔴 |
| Code Health Score | X/100 | ≥85 | 🟢/🟡/🔴 |

**Code Smells**: [List critical hotspots from radon if complexity >10 or MI <65]

---

## 🔧 Technical Health

| Area | Status | Details |
|------|--------|---------|
| Architecture Compliance | 🟢/🟡/🔴 | Service layer: X%, TDD: X% |
| Test Suite Speed | 🟢/🟡/🔴 | Parallel: Xs, Sequential: Xs |
| Database Integrity | 🟢/🟡/🔴 | Migrations: X pending/clean |
| Frontend Migration | 🟢/🟡/🔴 | Match-3: Complete, Slots: X% |

---

## 🚀 Deployment Readiness

- [ ] API endpoints complete (X/Y)
- [ ] Error handling & logging
- [ ] Performance benchmarks met
- [ ] Mobile responsive (Slots)
- [ ] Accessibility standards

**Critical Blockers**: [List P0 items blocking MVP]

---

## 🎯 Recommendations

1. [Top priority action based on red/yellow metrics]
2. [Second priority - technical debt or feature gaps]
3. [Third priority - optimization or polish]

---

```

## Execution Instructions

1. **Gather Metrics**: Run radon, pytest, scan _task/ directory
2. **Calculate Scores**: Derive percentages and health scores from raw data
3. **Map to Features**: Compare completed vs planned tasks
4. **Highlight Risks**: Flag architecture violations, test failures, deployment blockers
5. **Prioritize**: Use 🟢 (on track), 🟡 (needs attention), 🔴 (blocker) for visual triage
6. **Be Concise**: Scannable in 2 minutes, actionable in 5

## Status Legend
- 🟢 Green: On track, no action needed
- 🟡 Yellow: Needs attention, plan required
- 🔴 Red: Blocker, immediate action required
- ✅ Compliant / ⚠️ At Risk / ❌ Non-Compliant
