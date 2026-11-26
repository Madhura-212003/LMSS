# Admiezo full-stack project with general AI assistant

This archive contains the current frontend, backend, all 25 modules, database migrations, tests, VS Code tasks and production deployment files. It is a source distribution: dependencies are installed during setup. Private databases, uploads, credentials and machine-specific build output are intentionally excluded.

## Windows / VS Code setup

1. Extract the ZIP into a normal writable folder. Install Python 3.11+ and Node.js 20.9+ (production versions are documented in the IT guide).
2. Open the extracted `admiezo-lms` folder in VS Code.
3. In a PowerShell terminal run `powershell -ExecutionPolicy Bypass -File .\SETUP-WINDOWS.ps1`. Internet access is required to install pinned dependencies. Setup preserves existing accounts and creates no predefined users or learning content. For a fresh installation, run `backend/.venv/Scripts/python.exe backend/manage.py create_local_account` and enter the email, name, role, institution and campus. Enter a password or let the command generate one.
4. Edit `backend/.env`: set `AI_PROVIDER=gemini`, `AI_MODEL` to a model available to your provider account, and `AI_API_KEY` to your key. Do not put the key in frontend code. No provider account or paid key is included.
5. Use Terminal > Run Task > **Admiezo: Run all**. The backend uses port 8017 and frontend uses port 3100. Keep both ports free.
6. Open http://127.0.0.1:3100/lms/home. Sign in with an account created by your local operator. The sign-in fields start blank; no email or password is shipped in source.
7. Open AI tutor > AI tutor chat. **General questions** answers standalone questions without selecting a lesson. **Course lesson tutor** uses published lessons from an accessible course and preserves staff policy/review workflows. The existing assistant drawer also offers General and Lesson modes.

## Acceptance checks

- General: ask “Why is the sky blue?” without choosing a course. A real provider response should appear.
- Lesson: select an enrolled course and ask a question answered in its published lessons. Check grounding and flag an answer for staff review.
- Clear the general question/answer; check a blank question cannot be sent.
- With AI values missing, check an explicit configuration error appears instead of a simulated response.
- Sign out and verify authenticated AI endpoints are unavailable. Check request quotas and role/course permissions.
- Run `backend/.venv/Scripts/python.exe backend/manage.py test lms` from the project root; run `npm run typecheck`, `npm test` and `npm run build` from frontend.
- Follow `docs/FEATURES.md` and `deploy/GO-LIVE-CHECKLIST.md` for all 25 modules and production acceptance.

## Capabilities and limits

General AI uses provider knowledge; it does not browse the web, read private LMS records, remember previous questions or autonomously change records. Questions/answers are not stored as chat history. Course flagging explicitly saves excerpts for staff. The provider receives submitted prompts. AI can make mistakes.

Real AI requires working Gemini credentials and quota. Production live classes need institutional Jitsi; unrestricted production coding/labs need an isolated executor. Entra, PostgreSQL, Redis, private Azure Blob storage, antivirus, HTTPS and institution content must be configured by IT. Marketplace payments remain preview-only. This ZIP is not evidence that those external services have been deployed or live-tested.

Production instructions: `deploy/IT-HANDOFF.md` and `deploy/GO-LIVE-CHECKLIST.md`. The local passwords previously reset on the author's computer are not part of this archive; fresh setup generates fresh passwords.

Latest flow fixes and verification: `docs/FUNCTIONAL-FLOW-REVIEW.md`. Development artifacts use `.next-dev`; production builds use `.next`.

## Empty-data setup

Windows setup installs dependencies and applies migrations only. Local account creation is an explicit operator step. It does not seed courses, lessons, exams or practice records. Create your own content through the staff screens. Sample seeding commands remain manual opt-in developer tools; do not run them if you want an empty installation.

## Guided workflows

Every signed-in page includes a role-specific How to use this page guide. Read `docs/GUIDED-WORKFLOWS.md` for the corrected quiz return/resume flow, attempt limits and verification evidence.
