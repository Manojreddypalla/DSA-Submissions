# Maintaining the study notes

## Repository memory

- Study notes live in **DSA Notes** as one `Study Notes.md` per problem folder. The path inside **DSA Notes** matches the original submission folder. Keep the original submissions and their folders as they are.
- [Study Index](DSA%20Notes/Study%20Index.md) holds the user's review checkboxes, completed and remaining counts, and **Continue here** entry. Checkmarks mean the user reviewed the problem. Additions and note edits leave the checkmarks alone unless the user asks to change them.
- The baseline covers 120 folders and 262 original code files. Group Anagrams is the suggested first review. Read the index for the latest state.

## Updating the notes when asked

1. Read the index, the mirrored problem note, and the original submissions, including comments and saved statements. Compare the filenames in **Submitted code** against the source folder to find new attempts. Update the same Markdown page when attempts belong to the same problem.
2. Use the saved statement when available. Otherwise find the problem on its original provider using the folder name, method signature, and behavior of the submission. Verify the match, cite the original page, and summarize the question in your own words. Label an inferred question and leave out unverified constraints.
3. Explain the approach actually taken by the code, why it works, and its time and space costs. Identify materially different attempts or bugs when you see them. Copy each submission in full, with comments, into its own language-tagged code block in the problem note. Keep the user's writing under **My notes**.
4. For a new problem, add one unchecked entry under its existing section in the index. Recount checked and unchecked entries and update the displayed totals. Confirm the new links resolve before finishing.

## Working in DSA

Problem attempts, problem-solving patterns, complexity analysis and personal review.

## Where to start

Original attempts live under `C++/`, `CODEFORCES/`, `Data Structures & Algorithms/`, `Design Patterns/` and `leet code/`. The study tree mirrors those locations. Its index owns the review state.

Read [the progress record](progress.md) and the local entry point. 

[Open the local entry point](DSA%20Notes/Study%20Index.md)

## Research and documentation

For an applied connection, name the input size, invariant and complexity that make the algorithm relevant. Keep project-specific timings with the experiment. Preserve the source comments, original attempts and the learner’s checked state.

## Session handoff

Check the branch and working-tree changes before editing. Preserve unrelated changes and review the diff before finishing. Consult the shared agent registry and current priorities when available. After meaningful work, record the date, source or revision, result, open question and next action in the owning progress record. Synchronize a short decision or handoff centrally when it affects another workspace. A commit or push follows the scope of the current request.
