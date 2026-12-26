# Report template

Write in the user's language (keep code/commands in English). For long audits save as `/mnt/user-data/outputs/guardian-report.md` and share it with `present_files`; in chat give only the short summary.

## Chat summary (always)
```
✅ Checked: <what you actually ran/read - 1 line>
🔴 Top findings: 1) … 2) … 3) …   (Critical/High first, one line each)
💥 Crash status: <reproduced + cause | no crash found, N risks listed>
🛠 Fixed: <what> | Not fixed yet: <what> (want me to fix?)
⚠️ Not checked: <no network / no device / no prod access>
➡️ Next: <1-3 concrete steps>
```

## Full report structure
```
# Guardian Report - <project name>   (<date>)

## 1. Summary
- Overall risk: Critical | High | Medium | Low  (one sentence why)
- Counts: Critical X · High X · Medium X · Low X · Info X
- Crash status in one line
- What was checked and how (static review / scripts / tests run / local run / agents)

## 2. What was NOT checked (be explicit)

## 3. Findings (sorted by severity)
### F-01 <title>   [Critical|High|Medium|Low]  Status: Fixed | Open
- Where: file:line
- What is wrong (plain language, 2-3 sentences)
- How it can be abused / how it breaks (the realistic scenario)
- Evidence: CONFIRMED (test/trace) | LIKELY
- Fix: <change> (diff or snippet)  | Verification: <test/command and result>

## 4. Attack simulation results
Verdict table: # | Attack | Agent | Result (CONFIRMED/LIKELY/BLOCKED/NOT TESTABLE) | Where | Fix
- Attacks that worked
- Attacks that were blocked (controls to keep)
- Not testable and what is needed

## 5. Crash analysis
- If a crash was reported: facts → reproduction → hypotheses tested → root cause → fix → regression test
- If none: crash-risk table (where, when it crashes, likelihood, fix) + top 3 to fix first

## 6. What to watch for this type of app
Checklist specific to <app type> (from security-checklist.md section 14).

## 7. Recommended security level for your plan
Tier <0-3> and why; must-do before launch; do next; can wait (from security-by-plan.md).

## 8. Ads (only if relevant)
Status, issues, policy/consent notes, what to verify in the AdMob/AdSense dashboard.

## 9. Ideas & suggestions
Quick wins / Worth doing / Big bets (top 3 recommended).

## 10. Changes made (if code was fixed)
List of files changed, backup location, tests added, commands to re-verify.

## 11. Next steps (ordered)
```

## Tone and honesty checklist
- Plain words first, jargon second (explain a term once in a short phrase).
- Every finding has a location and a fix. No scare language, no vague "might be insecure".
- Never write "secure", "100% safe", or "no bugs". Write "no issues found in the N things checked".
- Do not pad: if only 3 things matter, report 3 things and list the rest briefly as Low/Info.
- Do not repeat secrets in the report - mask them and tell the user to rotate them.
