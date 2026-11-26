# General assistant delivery check — 26 November 2026

The main learner AI Tutor screen now defaults to General questions, with an explicit Course lesson tutor option. General mode calls the existing authenticated /api/lms/ai/chat endpoint; it never attaches lesson text. Course mode retains course access, published-lesson grounding, policy and flagged-answer staff review.

Executed against this source:
- Django full suite: 143 tests passed, including four new general-assistant tests covering no-enrolment questions/no lesson attachment, anonymous/blank denial, explicit provider configuration errors, and per-user quotas.
- Frontend TypeScript: passed.
- Frontend Node tests: 24 passed.
- Next.js optimized standalone build: passed. The initial sandbox build hit a Windows copy permission error; the permitted build rerun completed.

AI provider generation was mocked in automated tests. No live Gemini answer or browser interaction was verified in this delivery. Institution Jitsi, isolated executor, production SSO/storage/database services and all-role live acceptance remain IT checks. See START-HERE.md and deploy/GO-LIVE-CHECKLIST.md. This check does not certify a live institution deployment.
