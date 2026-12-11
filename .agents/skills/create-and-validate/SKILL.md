---
name: create-and-validate
description: Add a test program for a SlopLang feature with create-test-program, then verify it with validate
---

# Create and Validate

Use this when a SlopLang feature needs an end-to-end demo that is proven to pass
the project's full checks. It composes two focused skills.

## Workflow

1. Load the `create-test-program` skill and follow it: read the spec, write
   `examples/<feature>.slop`, capture its exact stdout, and add the matching row
   to `tests/test_example_outputs.py`.

2. Load the `validate` skill and follow it: run the test suite, formatting check,
   linter, and type check from the project root.

3. Report the final result: the example added, the exact output pinned, and which
   checks passed or failed. Fix failures and rerun `validate` before finishing.

## Done When

- The example and its exact-output test come from the `create-test-program` steps.
- The `validate` checks all pass.
