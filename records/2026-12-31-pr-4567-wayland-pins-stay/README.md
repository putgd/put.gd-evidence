# PR #4567 (#4554): Wayland pins survive display switch-off, plug-in, and rescale

Synthetic pin images on Debian 13 KDE Plasma Wayland (two displays: `Virtual-0` at 150% + `Virtual-1` at 100%) and Omarchy Hyprland Wayland, comparing `26.1231.12934-nightly` vs commit `a55482cba0`:

- `kde-before-disable-old.png`: Before fix (`26.1231.12934-nightly`), magenta pin on Display 1 before Display 2 is switched off.
- `kde-after-disable-bug.png`: Before fix (`26.1231.12934-nightly`), switching Display 2 off closes all pins (`pin.list == []`).
- `kde-after-disable-fixed.png`: After fix (`a55482cba0`), switching Display 2 off keeps Display 1's magenta pin at `(120, 120)` and moves Display 2's green pin onto Display 1 at `(540, 306)`.
- `kde-after-enable-fixed.png`: After fix (`a55482cba0`), switching Display 2 back on keeps Display 1's magenta pin at `(120, 120)` and returns Display 2's green pin to `(1500, 200)` on Display 2.
- `omarchy-after-rescale-150.png`: After fix (`a55482cba0`) on Omarchy Hyprland Wayland, pin survives rescaling `1.0 -> 1.5` and remains draggable.
