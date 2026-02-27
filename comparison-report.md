# Claude Code: Single Agent vs Multi-Agent Comparison Report

**Date:** 2026-02-26
**Project:** E-Commerce Product API (FastAPI + SQLite + HTML/JS)
**Model:** claude-opus-4-6
**Experiment:** Build identical application using single-agent mode vs multi-agent (agent teams) mode

---

## Executive Summary

Both approaches successfully built an identical e-commerce API with **15 files**, **18/18 tests passing**, and **identical code quality** — in a single iteration with no rework. The multi-agent mode was **~35% faster** in actual work time but consumed **~188% more tokens** due to sub-agent overhead. Multi-agent also faced **permission coordination challenges**, with 2 of 4 sub-agents denied write access, requiring the main agent to compensate.

---

## Head-to-Head Comparison

| Metric | Single Agent | Multi Agent | Winner |
|---|---|---|---|
| **Build Time (actual work)** | 6m 56s | 4m 30s | Multi-Agent (-35%) |
| **Total Token Usage** | ~41k | ~118k (62k main + 56k agents) | Single Agent (-65%) |
| **Context Window Used** | 20% | 31% (main only) | Single Agent |
| **Files Created** | 15 | 15 | Tie |
| **Tests Passing** | 18/18 (100%) | 18/18 (100%) | Tie |
| **Code Quality** | Excellent | Excellent (identical) | Tie |
| **Issues Encountered** | 2 minor | 3 (incl. permission denials) | Single Agent |
| **User Prompts Needed** | 2 | 3 | Single Agent |
| **Iterations (rework)** | 1 (none) | 1 (none) | Tie |
| **Rate Limit Hit** | No | Yes (~20 min pause) | Single Agent |

---

## Visual Comparisons

### Build Execution Time
```
Single Agent  ████████████████████████████████████████████████████  6m 56s
Multi Agent   ██████████████████████████████████                    4m 30s
                                                                   ▲ 35% faster
```

### Token Usage
```
Single Agent  ████████░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  ~41k tokens
Multi Agent   ████████████████████████████████████████░░  ~118k tokens
              ├── Main agent: 62k ──┤├─ Sub-agents: 56k ┤
                                                         ▲ 188% more tokens
```

### Token Breakdown (Multi-Agent Sub-Agents)
```
Backend Agent   ████████████████  14.9k  [DENIED - main took over]
Tests Agent     ████████████████  14.8k  [SUCCESS]
Frontend Agent  ██████████████░░  13.7k  [DENIED - main took over]
Docs Agent      █████████████░░░  12.4k  [SUCCESS]
```

### Context Window Utilization
```
                    0%    20%    40%    60%    80%   100%
Single Agent        ├█████┤░░░░░░░░░░░░░░░░░░░░░░░░░░░│  20%
Multi Agent (main)  ├████████░░░░░░░░░░░░░░░░░░░░░░░░░│  31%
```

### Build Timeline — Single Agent (Sequential)
```
11:20:15                                                     11:27:11
│                                                                   │
│ Backend API (2m48s) │ DB Seed │Frontend│ Verify (1m3s) │Tests│Docs│
│█████████████████████│█████████│████████│███████████████│█████│████│
│                                                                   │
└───────────────── 6 min 56 sec total ─────────────────────────────┘
```

### Build Timeline — Multi Agent (Parallel + Sequential)
```
11:48:15                              11:49:20    ~12:00   12:20:43
│                                          │         │          │
│  ┌─ Backend Agent (27s) ─── DENIED ─┐    │         │          │
│  ├─ Frontend Agent (22s) ── DENIED ─┤    │         │          │
│  ├─ Tests Agent (32s) ──── SUCCESS ─┤    │         │          │
│  └─ Docs Agent (21s) ───── SUCCESS ─┘    │         │          │
│         PARALLEL PHASE                   │         │          │
│                                          │         │          │
│  Main writes backend+frontend ───────────┤         │          │
│                                     Rate Limit     │          │
│                                     (~20 min)      │          │
│                                                    │          │
│                                         Install + Seed + Test │
│                                                               │
└──── ~4 min 30 sec actual work ────────────────────────────────┘
      (~32 min wall clock due to rate limit)
```

---

## Issue Comparison

### Single Agent Issues
```
┌─────────────────────────────────────────────────┐
│  #1  python → python3 command not found          │  Severity: Low
│      Resolution: Switched to python3             │  Impact: ~5 sec
├─────────────────────────────────────────────────┤
│  #2  pip → pip3 wrong Python path                │  Severity: Low
│      Resolution: Used pip3                       │  Impact: ~10 sec
└─────────────────────────────────────────────────┘
```

### Multi-Agent Issues
```
┌─────────────────────────────────────────────────┐
│  #1  Backend agent DENIED write permissions       │  Severity: Medium
│      Resolution: Main agent took over             │  Impact: Wasted ~15k tokens
├─────────────────────────────────────────────────┤
│  #2  Frontend agent DENIED write permissions      │  Severity: Medium
│      Resolution: Main agent took over             │  Impact: Wasted ~14k tokens
├─────────────────────────────────────────────────┤
│  #3  Rate limit hit (parallel API calls)          │  Severity: High
│      Resolution: User added funds, ~20 min wait   │  Impact: +20 min wall clock
└─────────────────────────────────────────────────┘
```

---

## Agent Coordination Analysis (Multi-Agent Only)

### Work Distribution
```
                          Files Written
Main Agent (orchestrator) ████████████████████  9 files (60%)
Tests Agent               ████████             4 files (27%)
Docs Agent                ████                 2 files (13%)
Backend Agent             ░░░░░░░░░░░░░░       0 files (DENIED)
Frontend Agent            ░░░░░░░░░░░░░░       0 files (DENIED)
```

### Agent Success Rate
```
Launched: 4 sub-agents
Success:  2 (50%)  ████████████████████░░░░░░░░░░░░░░░░░░░░
Denied:   2 (50%)  ░░░░░░░░░░░░░░░░░░░░████████████████████
```

---

## Scoring Summary

| Category | Single (1-5) | Multi (1-5) | Notes |
|---|---|---|---|
| Speed | 3 | 4 | Multi 35% faster in actual work time |
| Token Efficiency | 5 | 2 | Multi used 188% more tokens |
| Reliability | 5 | 3 | Multi had permission denials + rate limit |
| Code Quality | 5 | 5 | Identical output |
| User Experience | 5 | 3 | Multi needed extra prompts, permission management |
| Scalability Potential | 2 | 4 | Multi shines with larger projects |
| **Overall Score** | **4.2** | **3.5** | **Single agent wins for small projects** |

```
Overall Score Comparison

Single Agent  ████████████████████████████████████████████  4.2 / 5.0
Multi Agent   █████████████████████████████████████         3.5 / 5.0
```

---

## Key Findings

### 1. Single Agent is Better For Small Projects
For a well-defined, moderate-sized project (15 files), single-agent mode is more efficient. It uses fewer tokens, encounters fewer coordination issues, and requires less user involvement.

### 2. Multi-Agent Speed Advantage is Real But Costly
The 35% speed improvement comes at a 188% token cost increase. Each sub-agent loads its own system prompt (~18k tokens), which is significant overhead for small tasks.

### 3. Permission Model is the Biggest Multi-Agent Challenge
50% of sub-agents were denied write permissions. This is the primary friction point — users must manage permissions for each agent separately, and denied agents waste their full token budget.

### 4. Multi-Agent Shows Resilience
When 2 sub-agents failed, the main agent seamlessly took over. This fallback pattern worked well but negated the parallelism benefit for those tasks.

### 5. Rate Limits are a Real Concern for Multi-Agent
Parallel API calls consume quota faster. The multi-agent session hit rate limits, adding 20 minutes of wall-clock time despite being faster in actual work time.

### 6. Code Quality is Identical
Both approaches produced the same architecture, same test coverage (18/18), and same code patterns. The output quality is independent of the execution mode.

---

## When to Use Each Mode

| Use Single Agent When... | Use Multi Agent When... |
|---|---|
| Project has < 20 files | Project has 50+ files across many modules |
| Tasks are sequential/dependent | Tasks are clearly independent (e.g., microservices) |
| Token budget is a concern | Speed is the top priority |
| Simple permission model preferred | Team has pre-configured agent permissions |
| Debugging/troubleshooting needed | Large-scale code generation or migration |

---

## Recommendation

For **small-to-medium projects** like this e-commerce API, **single-agent mode is the better choice**. It's simpler, cheaper, and more reliable.

Multi-agent mode becomes valuable for **large projects** where independent components can truly be built in parallel without permission friction — think monorepo migrations, multi-service architectures, or large test suite generation.

---

*Report generated from session logs on 2026-02-26 using Claude Opus 4.6*
*Source data: [claude-single-flow/metrics.md](./claude-single-flow/metrics.md) | [claude-parallel-flow/metrics.md](./claude-parallel-flow/metrics.md)*
