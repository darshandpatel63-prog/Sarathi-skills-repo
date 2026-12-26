# Audit report (2026-12-26)

Baseline: main at c35193b, 46 skills.

## Existing
Router, management, file, development, writing, learning and research skills; four bundled skills; scripts, tests and legal files.

## Gaps found and status
| Priority | Gap | Status |
|---|---|---|
| 1 | Skill manager was instructions only | Script and tests added |
| 2 | Language and format coverage was a short list | Reference tables added |
| 3 | No skills for mobile, agent building, marketing, business, office, engineering, open source | Added |
| 4 | Platform paths unsupported by sources | Documented with evidence level |
| 5 | Sources lacked commit and license data | Automated inventory added |

## Weak or overlapping
- Most skills are short workflow guides without examples or behavior tests.
- Bundled skills overlap with software-development, web-ui-design and code-review-security. Kept; the router picks one.
- Bundled skill authorship is unverified (see NOTICE).
- No exact duplicate names or descriptions.

## Security
- Validator: 1 warning, a sentence that advises against piping downloads to a shell (false positive).
- security_regression_map.py runs git and also executes commands supplied to it (subprocess at line 136); only give it commands you trust.
- Other bundled scripts showed no network or process patterns. This was a pattern search, not a full review.
- External sources: not audited for code or network behavior.

## Compatibility
No agent was tested. See COMPATIBILITY.md.
