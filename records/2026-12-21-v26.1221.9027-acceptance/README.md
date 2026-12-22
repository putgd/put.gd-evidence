# Stable v26.1221.9027 acceptance

The stable release was published on 2026-12-21 at 23:06:01 UTC from commit 0dddb5d091ae16a0d9a7a04959e8435c7e762d68, release run 50840258518. The [results](results.json) identify all 19 files by SHA-256 and list every prepublication check by ID, profile, desktop and matrix line where available. The exact-file audit covered provenance, notices, corresponding source and stable vulnerability policy. It passed with no policy blockers. This does not mean the scan found no vulnerabilities.

## Release exception

Of 632 required checks, 395 passed, 36 failed and 201 were not run or finished. The owner trimmed the remaining work at 21:10 UTC and approved publication at 22:58 UTC. At 23:03 UTC the owner made a one-release exception to the runbook, saying “yes, mark it passed and publish it”. The publisher's passed status records that decision. Every failure and unfinished check retains its actual result.

Tests covered native packages and AppImages across physical and guest Linux desktops including Cinnamon on X11, Plasma on X11 and Wayland, GNOME Wayland, Budgie and Hyprland. The row list distinguishes planned coverage from passes. Failure entries carry issue numbers in the desktop repository. At 125% the forced 53 px ruler retained 20 of 100 rows on 9027 versus 100 on 8716, both with warnings. The separate silent partial and the warned Kate and Konsole results remain failures. In alternating pairs, Fedora Chromium was exact in 8/10 on 9027 and 6/10 on 8716. Omarchy Foot stopped early in 5/12 and 4/12 respectively.

## Release day

Of the 57 checks pending at publication, 55 passed and two failed. All six public checks passed. After signing, 47 of 49 passed. Rows 24, 27 and 30 captured the full desktop instead of a region. Ubuntu and Aurora guests used the Fedora builder. Rows 46 and 48 failed on NixOS with nix-ld on Hyprland and Plasma. 8716 installed 9027 correctly but could not restart automatically because it hardcoded /bin/bash. The fix in 0b058345c is included in 9027, whose own restart succeeded on both desktops.

Website deployment and signed Cachix retrieval both passed. The cache check used an isolated store because the host already had a local build. Local dependencies were copied without requiring cache signatures. The application was absent before the download and required the trusted cache signature. Worker receipt hashes identify the private inputs. The public record omits machine identifiers, local file paths and private desktop evidence.
