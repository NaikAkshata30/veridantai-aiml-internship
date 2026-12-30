# Skill Extraction Evaluation

## Dataset

- Total resumes in project: 20
- Resumes manually labelled for evaluation: 10
- Evaluation method: Compare extracted skills against manually labelled skills.
- Extraction approach: Dictionary-based matching using regular expressions.

## Results

| Metric | Result |
|---|---:|
| True Positives | 62 |
| False Positives | 0 |
| False Negatives | 0 |
| Precision | 100% |
| Recall | 100% |

## Evaluation Interpretation

The extractor correctly identified all 62 manually labelled skill instances
across the 10 evaluated resumes.

No false positives or false negatives were observed in this evaluation sample.

These results apply to the evaluated synthetic dataset and do not guarantee
the same performance on unseen resumes.

## Three Extraction Issues and Fixes

### 1. JavaScript alias matched Node.js

- Issue: The short alias `js` incorrectly matched the `.js` suffix in `Node.js`.
- Fix: Added a special regular expression boundary for the `js` alias to
  prevent matching when it is preceded by a period.
- Result: `Node.js` and `JavaScript` are detected independently.

### 2. Plural REST API wording was missed

- Issue: The dictionary recognized `REST API` but initially missed
  phrases such as `REST APIs` and `RESTful APIs`.
- Fix: Added plural aliases to the REST API skill dictionary.
- Result: Singular and plural variations are recognized.

### 3. Standalone C programming references were missed

- Issue: A phrase such as `I know C.` was not initially detected because
  matching a single-letter language requires contextual handling.
- Fix: Added contextual patterns for phrases such as `know C`,
  `C programming`, and `programming in C`.
- Result: C can be identified without incorrectly matching C++ or C#.

## Limitations

- The extractor relies on predefined skill names and aliases.
- Skills expressed using unfamiliar wording may not be detected.
- Contextual meaning is not fully understood by the regex-based approach.
- Manual labels cover only 10 of the 20 resumes.

## Conclusion

The evaluation achieved 100% precision and 100% recall on the
10 manually labelled synthetic resumes. Further testing on unseen
resumes is required to assess generalization.