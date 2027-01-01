# Delete… in History for a capture that is only on this computer

For putgd/put.gd-desktop#4605 (issue #4550). All content is made up.

- `before-menu-gnome.png`: nightly 26.1231.13071 on Ubuntu 26.04 GNOME in a lab container. The menu of a saved capture has no command to delete it.
- `after-menu-gnome.png`, `question-gnome.png`, `deleted-gnome.png`: the package of commit ef2f612fa8f4439ac34d5ddd63eb6a1f096f63d4 on the same desktop. The menu with **Delete…**, the question, and History afterwards.
- `after-menu-omarchy.png`, `question-omarchy.png`, `deleted-omarchy.png`: the same package build on Omarchy. The question and the deletion here came from the Delete key.
- `question-original.png`, `question-stays.png`, `question-online.png`, `question-permanent.png`, `question-several.png`: the other versions of the question, from the UI catalog that CI rendered at commit 5e608197e0f3e3493c18aef73323a30739614446. The wording hasn't changed since.
