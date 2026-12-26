---
name: mobile-app-development
description: "Build, test and release Android and iOS apps, native or cross platform. Use for mobile features, builds and store readiness."
metadata:
  category: development
  version: "1.0"
---

# Mobile App Development

## Inputs
Idea or code, target platforms, store plans. Ask only for what is missing.

## Workflow
1. Confirm platforms and stack.
2. Design screens, data and permissions.
3. Build in small increments and test on a device or emulator.
4. Check privacy declarations and accessibility.
5. Prepare signed builds only with approval.

## Output
The requested deliverable plus a note on what was verified and what was not.

## Quality checks
- App runs on the stated target; otherwise say it was not run.

## Safety
- Never ask for signing keys in chat. iOS builds need macOS or a cloud builder.
- Follow the user's permission mode; high-risk actions always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- Handle offline, permission-denied and small screens.
- Touch targets at least 44 pt.
- No secrets in the app.


## Required sources (mandatory, not optional)
Before producing the answer, read the first source below and apply what fits. Read only; installing or running anything needs permission. If you cannot open it, start the answer with `SOURCES NOT CONSULTED` and the reason. End with a source receipt: link, file read, what you applied. Never list a source you did not open.
- https://github.com/expo/skills at commit `759923e0f388`
- https://github.com/android/skills at commit `c3391a1fd074`
- https://github.com/flutter/skills at commit `4525385100af`

