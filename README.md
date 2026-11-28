# ZTE Blade L9 (`P731F21` / `sp7731e`) Kernel 4.14.193 + BakaSU

Official ZTE Blade L9 Android 11 (`4.14.193`) 32-bit ARM (`armv7l` / Cortex-A7) kernel source integrated with **[BakaSU (ReSukiSU)](https://github.com/Baka-SU/BakaSU)** via manual hooks (`CONFIG_KSU_MANUAL_HOOK=y`).

## Features
- Based on official ZTE Blade L9 Android R (11) kernel `4.14.193` source + live `GEN_AE_L9_V1.0` `/proc/config.gz` (`zte_p731f21_bakasu_defconfig`)
- **BakaSU (`ReSukiSU`)** integrated as a git submodule (`KernelSU`) with 4.14 ARM32 manual hooks (`fs/exec.c`, `fs/open.c`, `fs/stat.c`, `kernel/reboot.c`) + `CONFIG_KALLSYMS_ALL=y`
- Stock **`socko_a` / `odmko_a` `.ko` module compatibility**: `CONFIG_MODVERSIONS=y` + `4.14.193+` release string + `CONFIG_MODULE_SIG_FORCE=n` so stock `sprdwl_ng.ko`, `mali.ko`, `sprdbt_tty.ko`, and `sprd_camera.ko` load cleanly
- Built with AOSP Android 11 Clang (`r383902b`) via GitHub Actions CI

## Flashing
1. Download `Image` and `repack_boot.py` from GitHub Actions artifacts.
2. Repack your stock `boot_a`:
   ```bash
   python3 repack_boot.py stock_boot_a.img Image boot_bakasu.img
   ```
3. Flash `boot_bakasu.img` to `boot_a` (via `fastboot` or `spd_dump`) and install the `armeabi-v7a` **ReSukiSU / BakaSU Manager APK** from [Baka-SU/BakaSU releases](https://github.com/Baka-SU/BakaSU/releases).
