# Day 7 – Fairness and Bias Analysis

## 1. Excluded Personal Attributes

The resume-matching system deliberately excludes the following personal attributes from its input data and matching process:

- **Name:** No candidate names are included; resumes use anonymous IDs (R1–R15).
- **Gender:** No gender information is collected or used.
- **Age:** No age or date-of-birth information is collected or used.
- **College:** No college or institution names are included or used for ranking.

The matching algorithm uses only resume-related skills, technical experience and job descriptions.

## 2. Risks of Automatically Ranking People

1. Automatic ranking may introduce bias and unfairly disadvantage certain candidates.
2. Candidates may rank lower because they use different wording for skills, even when they have equivalent abilities.
3. TF-IDF may favour keyword-heavy resumes instead of evaluating actual knowledge and practical experience.
4. The system may overlook transferable skills, career breaks and non-traditional education or experience.
5. Recruiters may rely too heavily on automated scores, resulting in unfair hiring decisions. Human review is necessary before making any final decision.

## Conclusion

Excluding personal attributes helps reduce direct discrimination, but it does not guarantee completely fair or unbiased results. This system should assist human recruiters, not replace their judgment.