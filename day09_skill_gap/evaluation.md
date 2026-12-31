
# Skill Extraction Evaluation

## Dataset

- Total synthetic resumes: 20
- Manually labelled resumes: 10
- Canonical skills in dictionary: 79
- Evaluation method: Compare extracted skills against manually reviewed resume labels.
- Extraction approach: Dictionary-based matching using regular expressions.

## Evaluation Results

| Metric | Result |
|---|---:|
| True Positives | 82 |
| False Positives | 0 |
| False Negatives | 0 |
| Precision | 100% |
| Recall | 100% |

## Evaluation Interpretation

The extractor identified all 82 manually labelled skill instances across the 10 evaluated resumes.

No false positives or false negatives were observed in this evaluation sample.

Important limitation: The skill dictionary and aliases were refined using the same synthetic resume set. Therefore, these results represent an in-sample evaluation and may overestimate performance on unseen resumes. An independent test dataset is required to measure generalization reliably.

## Extraction Issues and Fixes

### 1. Go and R language detection

- Issue: Phrases such as "Experienced in Go" and "Python, R and SQL" were not detected correctly.
- Fix: Added contextual regular-expression patterns to recognize Go and R in programming and skill-list contexts.
- Result: Both languages are now detected without matching ordinary uses of the word "go" or the letter "r".

### 2. JavaScript alias matched Node.js

- Issue: The short alias `js` incorrectly matched the `.js` suffix in `Node.js`.
- Fix: Added a special regular-expression boundary for the `js` alias.
- Result: Node.js and JavaScript are detected independently.

### 3. C, C++ and C# confusion

- Issue: The extractor incorrectly identified C when the text mentioned C++ or C#.
- Fix: Added contextual patterns for standalone C and excluded C++ and C# from plain C matching.
- Result: C, C++ and C# are correctly distinguished.

### 4. Missing skill variations

- Issue: Some skills were missed because the resume used different wording, such as "asynchronous APIs" and "cleaning large datasets".
- Fix: Expanded the skill dictionary with additional aliases.
- Result: The extractor recognizes more variations of the same skill.

## Limitations

- The extractor relies on predefined skill names and aliases.
- Unfamiliar wording and implicit skills may still be missed.
- Contextual meaning is not fully understood by the regex-based approach.
- Only 10 of the 20 synthetic resumes were manually labelled.
- Evaluation results are based on the same synthetic resume set used to refine the dictionary.

## Conclusion

The updated extractor achieved 100% precision and recall on the 10 manually labelled synthetic resumes, identifying 82 skill instances.

Although the results are encouraging, independent evaluation on unseen resumes is necessary to assess real-world performance.
