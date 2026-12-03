---
name: create-test-program
description: Add a runnable example for a SlopLang language feature and pin its exact stdout in tests/test_example_outputs.py
---

# Create a Test Program

Turn a language feature into an end-to-end demo: one runnable program in `examples/`
and one exact-output test in `tests/test_example_outputs.py`.

## Workflow

1. **Read the spec first.** Open `docs/spec.md` and find the section that defines the
   feature (values, variables, control flow, functions, built-ins, operators, errors,
   grammar). Use the spec's rules and wording, not assumptions from `README.md`.
   If the feature spans sections (for example, an operator and its precedence), read
   all of them. Note the exact output format: booleans print as `✅`/`❌`, nil prints
   as `nil`, and `hallucinate` separates arguments with spaces and ends with a newline.

2. **Pick a descriptive name.** Use `examples/<feature>.slop`, for example
   `examples/short_circuit.slop` or `examples/string_escapes.slop`. Check that the
   file does not already exist; never overwrite an example without reading it first.

3. **Write the example.** Follow SlopLang source rules from the spec:
   - Statements end with `✨`; block closing braces do not.
   - Comments start with an em dash `—`.
   - Strings use smart quotes `“ ”`; straight quotes are a lexical error.
   - Conditions are bare (no parentheses) and must be booleans.
   - Show the feature directly and make its result obvious. A short program that
     prints a few labeled results is better than a large unrelated program.
   - Keep the demo deterministic, self-contained, and free of errors, user input,
     and anything from the spec's non-goals.

4. **Run it and capture the real output.** Prefer the `run_slop` tool; otherwise run:

   ```bash
   uv run sloperator.py examples/<feature>.slop
   ```

   Confirm exit code `0`, empty stderr, and non-empty stdout. Copy the stdout
   byte-for-byte, including trailing newlines and blank lines.

5. **Add the exact-output test.** `tests/test_example_outputs.py` complements
   `tests/test_examples.py`: the latter only proves every example runs cleanly, while
   this file pins what each demo actually prints. If the file does not exist, create it
   with this structure:

   ```python
   """Exact stdout for feature demos in examples/."""

   from pathlib import Path

   import pytest

   from sloperator.runner import run_source

   EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


   @pytest.mark.parametrize(
       ("filename", "expected"),
       [
           # Add one row per example.
       ],
   )
   def test_example_output(filename: str, expected: str):
       result = run_source((EXAMPLES / filename).read_text(encoding="utf-8"))
       assert result.stderr == ""
       assert result.exit_code == 0
       assert result.stdout == expected
   ```

   Append a row for the new example:

   ```python
   (("<feature>.slop", "line one\nline two\n"),)
   ```

   Write the expected string as a literal that matches stdout exactly. Use a
   triple-quoted string when the output contains double quotes or spans many lines;
   keep smart quotes and emoji exactly as the interpreter prints them. Do not normalize
   whitespace or use `.strip()`.

6. **Verify the test.** Run the focused test first:

   ```bash
   uv run pytest tests/test_example_outputs.py -k <feature>
   ```

   Then run the full validation from the repo root, as required by `AGENTS.md`:

   ```bash
   uv run ruff format
   uv run pytest
   uv run ruff format --check
   uv run ruff check
   uv run ty check
   ```

## Done When

- `examples/<feature>.slop` exists, demonstrates the feature, and exits `0` with
  empty stderr.
- `tests/test_example_outputs.py` contains a case whose expected stdout matches the
  example exactly.
- All four validation checks pass.
