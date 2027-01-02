# Practice Guide — Building Python Fluency

This guide explains how to practice the skills covered in the assignments so that you can write Python independently, not just complete the exercises. The assignments provide structure; deliberate practice turns that structure into fluency.

## 1. Why Practice Beyond the Assignments

Completing an exercise once shows that you can follow a worked pattern. Real fluency comes from being able to:

- Recall syntax and patterns without looking them up.
- Predict what code will do before running it.
- Break a problem into small, testable steps.
- Read error messages and debug systematically.
- Adapt familiar patterns to unfamiliar problems.

Aim for short, frequent sessions (20–40 minutes, several times per week) rather than one long session.

## 2. A Simple Practice Loop

Use this loop for every exercise or practice problem:

1. **Predict** — Before writing or running code, predict the output, resulting types, and possible errors.
2. **Write** — Write the smallest version that works. Avoid copying from the README; retype it from understanding.
3. **Run** — Run the code and compare the result with your prediction.
4. **Explain** — Say or write in your own words why it works. If you cannot explain a line, investigate it.
5. **Extend** — Change one thing: new input, an edge case, a different data type, or a small new feature.

If your prediction was wrong, that is the most valuable moment to learn. Record what surprised you and why.

## 3. Weekly Routine

A balanced week might include:

- **Assignment work (50%)** — Complete the current module's 20 exercises in order.
- **Drills and review (25%)** — Re-solve 2–3 exercises from earlier modules from memory, without looking at your previous solution.
- **Mini-project (25%)** — Build a small program that uses the current module's concepts together with earlier ones.

Suggested rhythm: one 30–45 minute session for new material, one shorter review session later in the week, and one session for your mini-project. Revisit an older module every two weeks.

## 4. High-Value Practice Methods

### Prediction drills
Read a short snippet and write down the output and types before running it. This builds accurate mental models of Python.

### Explain-it-back
Explain a concept out loud or in writing as if teaching a classmate. For example: "A list is mutable, so appending inside a function changes the original list; rebinding with `+` creates a new list." If you cannot give an example and a counterexample, review the topic.

### Write from a blank file
Close your notes and re-create a solution from scratch. Repeat until you can produce the pattern without reference material.

### Break it on purpose
Introduce a bug (wrong type, off-by-one index, wrong indentation, wrong scope) and practice reading the traceback. Learn to identify the error type, the line, and the cause.

### Vary the requirements
After solving an exercise, change the prompt: add validation, handle an empty input, support a second data type, or return a value instead of printing. This prevents memorizing one fixed answer.

### Spaced review
Keep a short list of concepts that surprised you. Review them after one day, one week, and one month. Use the assignment READMEs as prompts; do not reread solutions unless you are truly stuck.

## 5. Mini-Projects by Unit

Build one small project per unit. Keep it to 30–60 lines and add a new feature only after the basic version works.

### Unit 1 — Programming Foundations
- A profile formatter that reads a name, age, and height, converts types, and prints a formatted summary.
- A temperature or unit converter with a small menu of choices using `if`/`elif`/`else`.
- A password checker that reports which conditions pass or fail.

### Unit 2 — Sequences, Iteration, and Indexing
- A shopping list manager that adds, removes, and prints items in a loop.
- A number-statistics program that loops over a list and reports total, average, minimum, and maximum without built-ins.
- A string slicer tool that prints initials, reversed words, or every other character.
- A simple menu-driven program using `while` with an exit option.

### Unit 3 — Dictionaries
- A word-frequency counter for a sentence or file.
- A contact book mapping names to phone numbers with add, lookup, update, and delete operations.
- A gradebook with nested dictionaries that reports each student's average and letter grade.
- A mini inventory where dictionaries map items to quantities and prices.

### Unit 4 — Functions and Scope
- A small utility module with reusable functions for input validation, calculations, and formatting.
- A command dispatcher that maps strings to functions in a dictionary.
- A memoized Fibonacci or factorial function with timing or call counting.
- A decorator that logs calls or validates arguments.

### Unit 5 — Classes and Objects
- A `BankAccount` class with deposits, withdrawals, and independent balances.
- A `Library` and `Book` model using composition and lists of objects.
- A shape hierarchy using abstract base classes and polymorphic `area()` calls.
- A dataclass-based task tracker that can be sorted and filtered.

## 6. Suggested Eight-Week Schedule

- **Week 1:** Modules 1–3 (variables, print/input, conditionals) + unit 1 mini-project.
- **Week 2:** Modules 4–5 (lists, tuples) + list manager project.
- **Week 3:** Modules 6–7 (loops, indexing) + string/list utility project; review week 1.
- **Week 4:** Module 8 (dictionary basics) + word counter project.
- **Week 5:** Modules 9–10 (dictionary intermediate/advanced) + gradebook project; review weeks 2–3.
- **Week 6:** Modules 11–13 (functions and scope) + utility module project.
- **Week 7:** Modules 14–15 (classes basics/intermediate) + bank account or library project.
- **Week 8:** Module 16 (classes advanced) + shape hierarchy project; review all earlier modules and redo weak exercises.

This is a guide, not a race. If a topic feels shaky, spend an extra session repeating its exercises from scratch before moving on.

## 7. Using AI and Online Resources Responsibly

- Attempt the exercise yourself first, even if briefly.
- Ask for a hint, a concept explanation, or a review of your code before asking for a full solution.
- When you receive code, retype it mentally, explain each line, then rewrite it from memory the next day.
- Never paste an answer without testing it on multiple inputs and explaining why it works.
- Prefer official documentation (`docs.python.org`) and error messages over random snippets.

## 8. Self-Check: Are You Ready to Move On?

Before leaving a module, check that you can:

- Complete most exercises without notes or solutions.
- Predict the output of short snippets involving that topic.
- Explain common errors and fix them from the traceback.
- Solve a small unseen problem that combines the topic with an earlier one.
- Write a solution in more than one way when reasonable (e.g., loop vs comprehension, list methods vs manual loops).

## 9. When You Are Stuck

1. Read the traceback from the bottom up: error type, message, and line number.
2. Print intermediate values to check assumptions about types and contents.
3. Test one small piece in isolation instead of debugging a whole program at once.
4. Re-read the exercise prompt and verify every requirement.
5. Take a short break, then explain your code out loud or write the steps in plain English.
6. Ask a specific question: what you expected, what happened, and what you have tried.

Consistent practice with explanation and self-testing will make the skills stick far better than completing the exercises alone.
