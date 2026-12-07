<p align="center">
  <img src="assets/jump-logo.png" alt="JUMP — The Intellectual Leap" width="620">
</p>

# JUMP v0.1.0

**An experimental, portable agent skill for exploring structural analogies and prioritizing testable ideas.** JUMP helps structure an investigation; it does not replace evidence. This release preserves the original November 30, 2026 skill, Python ranker and tests.

## What it does

1. Define the problem, constraints, available evidence and evaluation budget.
2. Map structural relationships and propose a few candidates, including a conventional baseline.
3. Optionally rank supplied candidates with a local Python script. Reject known constraint violations.
4. Test the most promising candidate against independent evidence and report what remains uncertain.

## Use it

From the repository root, read [`SKILL.md`](SKILL.md). On an agent that supports the [Agent Skills format](https://agentskills.io/), import the skill folder as `jump`. If the host does not support importing skills, provide the skill and its references as context. Platform-specific installation was not tested for this release.

The optional ranker uses Python 3.9+ and the standard library. No API key, paid service or external dependency is required.

```sh
python scripts/jump.py < candidates.json
python -m unittest discover -s tests -v
```

Save this example as `candidates.json`:

```json
[
  {
    "name": "analogy",
    "fit": 0.8,
    "utility": 0.7,
    "feasibility": 0.6,
    "novelty": 0.9,
    "uncertainty": 0.3,
    "cost": 0.2,
    "violates_constraints": false
  }
]
```

The example returns a score of `0.645`. Inputs are subjective estimates from 0 to 1. Scores are heuristics, not probabilities or independent verification.

## Test evidence

- [Original archived result](TEST_RESULTS.txt): 6 tests passed.
- [December 7 rerun](verification/TEST_RERUN_2026-12-07.txt): 6 tests passed on Python 3.12.16.
- The tests cover hard constraints, structural fit, evaluation cost, invalid values, deterministic tie order and empty input.

## Scope and limitations

The script ranks candidates supplied to it. It does not independently create analogies, learn, simulate physical systems, or establish that an AI reasons better. See [scientific motivation](references/foundation.md) and the [proposed evaluation plan](references/benchmark-plan.md). This release contains no v0.2 or v3 features.

No open-source license has been selected for this release. Public visibility is not a grant of permission to reuse or redistribute the project.
