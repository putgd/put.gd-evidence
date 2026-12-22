# Map checks in a virtual machine: first red run on Ubuntu GNOME

Published 26.1221.9027 deb in a disposable Ubuntu 26.04 GNOME Wayland guest, started with `suite.py run --guest --red`
on 2026-12-22 (put.gd-desktop #2892, together with the open branches that hold the red runs).

`red-save-copy.png` is the guest's screen at the end of the red run of `editor.save_copy`. The check redacts part of the
picture and saves a copy. In a red run the redaction is removed before the copy is saved. The saved file then has no
redaction, and the check failed: "the file the chooser saved is the edited picture".
