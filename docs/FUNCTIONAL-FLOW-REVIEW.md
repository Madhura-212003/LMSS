# Functional flow review — 26 November 2026

## Fixed

- Restarted the identified Admiezo frontend after client navigation stalled following a production build. Only the LMS process on port 3100 was restarted.
- Development now uses `.next-dev`, separate from production `.next` artifacts. Production standalone container paths remain unchanged. Verified a production build while development remained running, then navigated successfully in the browser.
- Learner module entry points now start at Learner class schedule (F159), Lecture library / Search (F160), and Path catalogue / Search (F161). Sidebar and bare module routes share the same role-aware selection; explicit room/player/path URLs remain unchanged. SRS workflow screen order and staff role restrictions are preserved.
- Shared attachment guidance now says Choose a file when a course is already selected, and explains the disabled input when no course is selected. The earlier assignment message was misleading; the field itself was enabled.

## Browser verification

Opened all 25 module destinations in the existing Learner session using sidebar navigation. This verifies primary page routing, not every button for every role.

| Modules | Primary learner screens checked |
| --- | --- |
| F156–F160 | Course catalogue, Course Viewer, Library catalogue, live classroom (then corrected schedule entry), lecture player (then corrected library entry) |
| F161–F164 | Learner path view (then corrected path catalogue entry), Learner what next, AI tutor chat, Language preference |
| F165–F168 | Assignments, Feedback, Activities, Quiz catalogue |
| F169–F172 | Problem library, Lab catalogue, Skills catalogue, Practice library |
| F173–F176 | Exam catalogue, NEET catalogue, JEE catalogue, UPSC catalogue |
| F177–F180 | Placement catalogue, Career catalogue, Credential wall, Marketplace browse |

Verified the three corrected entry URLs and headings. Continued an existing path, opened its published lesson, and returned to the same path. Opened and cancelled an assignment submission dialog; confirmed the enabled attachment control and corrected helper text. Returned the side-panel browser to the signed-in overview. No learner answers or marks were submitted during browser review.

## Automated verification

- Full Django suite: 143 tests passed, including the existing all-ten-role/all-25-module read matrix (250 combinations), authorized actions for each role, role write denials, and domain lifecycle tests.
- Frontend Node tests: 28 passed, including new shared attachment rendering, build directory isolation and role-aware entry-point checks.
- TypeScript: passed.
- Next.js optimized standalone production build: passed.

Automated provider responses are mocked. This does not certify all 25 modules with every role through a real browser, nor live Gemini, Jitsi, isolated execution, Entra, PostgreSQL, Redis, Blob storage or antivirus services. IT must complete deploy/GO-LIVE-CHECKLIST.md. Marketplace remains preview-only.

## Local working project

The running source is `outputs/admiezo-lms`, served at http://127.0.0.1:3100 with backend 8017. Development and production output folders are excluded from the source ZIP. Keep backend/db.sqlite3 and backend/media when preserving local work; the archive excludes private data and credentials.
