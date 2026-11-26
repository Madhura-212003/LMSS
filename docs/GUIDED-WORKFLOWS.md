# Guided workflows — 26 November 2026

## What changed

Every signed-in page now has a visible role-labelled **How to use this page** guide before the module navigation. It contains three practical steps, prerequisite or empty-state guidance and authorized navigation shortcuts where useful. Guides cover all 25 modules and adapt to the current tab. Specialist roles get their own starting workspace. Restricted screens explain the required access rather than offering unauthorized actions.

Lesson and quiz views replace the normal page guide with instructions for the current activity. Creation/submission dialogs have Before you save instructions; the shared item editor covers resource, class, lecture, path, activity, coding, lab, skill, practice and exam forms. The guide describes actions, not completed progress. English guidance is authored; untranslated strings follow the existing English fallback.

### Functional corrections

- Linked quizzes retain the originating course and lesson. Back to lesson restores that viewer instead of redirecting to the general quiz catalogue. Other quiz entry points return to their originating module, including exam preparation.
- Leaving an unfinished attempt exposes Resume quiz. Resume refreshes active-attempt data from the server and preserves lesson context. Leaving does not stop or reset its timer. Logout clears the resume notice.
- Learner quiz lists show attempts used, configured maximum and whether an existing attempt can reopen. When the limit is reached, the start action is disabled and Results remains available. Linked lesson quizzes show the limit state too. The backend still enforces the limit.
- Attempt capacity is computed only for the current learner; other learners' answers and attempts are not returned. Staff query payloads do not inherit learner capacity.
- Assignment and result empty messages use the same loaded list that renders their records, avoiding contradictory empty messages during independent request loading.
- Opening a lesson starts the existing assistant in Lesson mode, while General remains selectable.

## Executed checks

- Full backend suite: 146 tests passed. Includes pagination/legacy quiz capacity, own-learner isolation, exhausted capacity, idempotent active-attempt resume and existing role/module/domain checks.
- Frontend suite: 31 tests passed. Guidance tests exercise all available tabs for ten roles across 25 modules and validate every offered guide destination against role permissions. TypeScript and production build passed.
- Browser: followed the home guide to My courses; opened the Mathematics lesson; verified its lesson guide and limit message. A temporary quiz verified lesson -> quiz -> same lesson, followed by Resume quiz -> same lesson. No answers were entered in that temporary attempt, and the temporary quiz, link and attempt were removed afterwards.
- Browser: opened the assignment submission dialog and checked save instructions; cancelled without submitting. Followed Read returned feedback and Return to assignments. Confirmed that an existing assignment no longer displays No assignments.

The runtime retains one Mathematics course, one enrolled learner, one lesson, one assignment and one quiz. The student's original three submitted quiz attempts and answers were preserved; its three-attempt limit was not raised or reset.

## Student starting route

Overview -> Open My courses -> Continue learning -> read lesson -> Mark lesson complete when ready. Use a linked quiz when attempts are available, or Review quiz results if the limit has been reached. Open Assignments -> Write submission -> Save. Use Read returned feedback after staff has marked the work; that page also links back to Assignments.

## Acceptance limits

Guidance is not a replacement for institutional training or server authorization. Automated checks cover all roles; browser verification here used the existing learner account, not every role on every screen. No live Gemini, institutional Jitsi, isolated execution, production SSO/storage or deployment certification was performed. Follow deploy/GO-LIVE-CHECKLIST.md. The source ZIP excludes the private local database, learner results and provider secrets; Windows setup creates accounts only.
