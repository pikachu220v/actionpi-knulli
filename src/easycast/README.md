# EasyCast · Action Pi v1.0.10

- **Dreamcast → Flycast → easycast** adds EasyCast as an optional standalone emulator in the game's advanced settings. Existing Flycast choices remain available.
- Vulkan rotates the game and menu together. Click **L3** for settings and use **SELECT+START** to exit. EasyCast has its own VMU and settings. Back up saves before switching emulators.
- EasyCast uses six GPU clock steps on the tested board. The launcher restores the prior GPU policy and upper limit two seconds after detecting the Mali menu. CPU scheduling stays automatic.
- The tester reported smooth gameplay at 1.5× and a successful return to the game list. Performance varies by scene and game.

Extract the EasyCast release source archive and adjust the local paths in release110/recipes/configure.sh and its toolchain file. Build from the archive root with Linux AArch64 GCC 13.3.1, CMake 3.31, target SDL2, curl headers and a matching ARM64 libcurl. Supply target SDK libraries separately. The archive includes the modified tree and dependency sources. The launcher uses the existing Action Pi Vulkan rotation loader. The separate profile lives under /userdata/system/easycast. The GPU helper uses a timeout fallback if the menu fails to return. Back up personal data before flashing.

[EasyCast 0.3.3](https://github.com/artmanul7/easycast/commit/5b5982c1a944b2e35f7f189901ffd47ee6c14c28) · [Flycast](https://github.com/flyinghead/flycast) · [GPL source / 전체 소스](https://github.com/pikachu220v/actionpi-knulli/releases/download/v1.0.10/easycast-v1.0.10-sources.tar.xz)
