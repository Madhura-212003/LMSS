# In-page YouTube lesson playback

## Current behavior — supersedes external video/search links

Teachers paste a specific HTTPS YouTube video URL into the Lesson content field, with a descriptive title above it. Published lesson readers and staff review render it as an embedded player on the same page. Students use the player's Play, Pause, volume and fullscreen controls. The app does not automatically open a YouTube tab or autoplay the video. YouTube's own branding and controls remain intact.

The previous outward subject/course search buttons have been removed. Search results cannot be played as a specific video. New courses need a selected video link from their teaching team; that link automatically renders as a player without an API key. The student lesson displays only saved teacher-added video players; the manual URL preview box has been removed. Teachers add or change video links in the lesson editor.

Accepted links include HTTPS youtube.com/watch, youtu.be, /embed and /shorts video URLs with a valid video ID. Lookalike domains and non-video/search/channel URLs are rejected. Lesson HTML remains escaped text. Embedded players use the standard youtube.com/embed URL and strict-origin-when-cross-origin referrer policy. The source follows https://developers.google.com/youtube/iframe_api_reference and YouTube's embedded-client identity requirements.

## Current local examples

- Mathematics: Introduction to fractions — Khan Academy, https://www.youtube.com/watch?v=kZzoVCmUyKg
- Mathematics: Numerator and denominator — Khan Academy, https://www.youtube.com/watch?v=3XOt1fjWKi8
- Science: States of matter — Khan Academy, https://www.youtube.com/watch?v=gBiF-OLUVTY

Private local lesson records are not included in the source ZIP. The teaching team can paste these links after fresh setup if desired.

## Verification

33 frontend tests, TypeScript and production build passed. Tests cover allowed embed sources, no outward app anchors, rejected lookalike/unsafe URLs, preserved lesson text and fullscreen configuration.

Actual browser playback of the fractions video was verified on a temporary localhost page rendered from the same LessonBody component. The player showed Pause video, elapsed time and a 5:41 duration, with video content and captions visible, without navigating away. The temporary test tab and server were closed afterwards. The signed-in LMS route could not be verified because its side-panel session is awaiting the user's current credentials. The Science video was selected from public Khan Academy search metadata; full playback of every selected video was not verified.

Video availability, regional restrictions, network access and the owner's embedding permissions still apply. If an owner disables embedding, staff should select another embeddable video. The app does not bypass YouTube restrictions.
