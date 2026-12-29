# Fix #4100: Before/After with draw-pick-draw and default-settings carry-over

Sanitized before/after screenshots from Kubuntu 26.04 (KDE Plasma Wayland), default settings (empty `annotationDefaults_`), running identical real mouse clicks and drags:
1. Draw red rectangle, switch to Highlight, draw Highlight #1, click the red rectangle, draw Highlight #2.
2. Draw Redact box, switch to Arrow, click the Redact box, draw Arrow #1, click Blue while Arrow #1 is selected, draw Arrow #2 (draw-pick-draw).
3. Switch to Rectangle, draw Rectangle #2 (default-settings carry-over).

- `before-v2-nightly.png` (`26.1228.11926-nightly`, `eb1720651`): Highlight #2 turns red (`#dc2626`) after clicking the red rectangle; draw-pick-draw arrows and Rectangle #2 are blue (`#3b82f6`).
- `after-v2-branch.png` (`fix/editor-selection-style-4100`, `bf8baa2a8356758af9f9c1b168903a4c4151b152`): Highlight #2 stays yellow (`#facc15`) after clicking the red rectangle, while draw-pick-draw arrows and Rectangle #2 stay blue (`#3b82f6`).
