# Action Pi Knulli v1.0.10

## English

Unofficial Knulli adaptation for the Helegaly Action Pi. Mali runs the menu and PPSSPP Vulkan in the same boot.

### What changed

- **Dreamcast → Flycast → easycast** adds EasyCast as an optional standalone emulator in the game's advanced settings. Existing Flycast choices remain available.
- Vulkan rotates the game and menu together. Click **L3** for settings and use **SELECT+START** to exit. EasyCast has its own VMU and settings. Back up saves before switching emulators.
- EasyCast uses six GPU clock steps on the tested board. The launcher restores the prior GPU policy and upper limit two seconds after detecting the Mali menu. CPU scheduling stays automatic.
- The tester reported smooth gameplay at 1.5× and a successful return to the game list. Performance varies by scene and game.

### Installation

Download this release's .img.xz and SHA256SUMS, verify the checksum and flash the whole SD card. Extract XZ first if required by your flashing tool. Flashing erases the selected card.

**On first installation, a black screen after the boot image is normal. Allow about 5 minutes: SHARE expansion and settings installation may restart the device once or twice before the menu appears. Keep power on until setup finishes.**

Saturn standalone settings: **L3 (click the left analog stick)**.

Brightness: **hold SELECT + Volume +/−**. Exit PPSSPP: **hold SELECT+START for about one second**. Emulator exit with the top HOME key works in RetroArch and remains disabled in PPSSPP. No game ROMs are included. ZRAM recovery: create an empty `ACTIONPI_ZRAM/DISABLED` file on BOOT to skip its startup.

### Verification and technical documentation

[EasyCast build and source](https://github.com/pikachu220v/actionpi-knulli/tree/v1.0.10/src/easycast)

Hardware trial with a temporary menu entry confirmed game output, SELECT+START, exit code 0 and GPU restoration. Six steps were enabled. Clock transitions were not counted. Fresh SD boot and persistent registration on these final images await hardware testing.

- [History](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/docs/HISTORY.md)
- [Architecture](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/docs/ARCHITECTURE.md)
- [Build and packaging](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/docs/BUILD.md)
- [Published files](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/docs/PUBLIC_FILES.md)
- [Sources and licenses](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/docs/SOURCES_AND_LICENSES.md)
- [Installation](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/docs/RELEASE.md)
- [Verification scope](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/docs/TESTING.md)

Board integration is based on [upstream Knulli's Action Pi board configuration](https://github.com/knulli-cfw/knulli-linux/tree/knulli-main/board/allwinner/a527/helegany-action-pi). This is an adaptation of an inherited image, not a complete from-source firmware build.

Raw IMG: 6,069,178,368 bytes. SHA256: c49f2bfbdbfdf9f6a132666342ff5db644753479981ec268d3c4490a31db41d1.

Yaba Sanshiro application source and build notes: [src/saturn-standalone](https://github.com/pikachu220v/actionpi-knulli/tree/v1.0.10/src/saturn-standalone); the matching full source archive is attached to this release.

---

## 한국어

Helegaly Action Pi용 비공식 Knulli 수정 배포판입니다. 같은 부팅에서 Mali 메뉴와 PPSSPP Vulkan을 사용합니다.

### 수정 내역

- 드림캐스트 게임별 고급 설정에서 **에뮬레이터 Flycast → 코어 easycast**를 선택하면 EasyCast 스탠드얼론으로 실행됩니다. 기존 Flycast와 코어 선택지도 유지됩니다.
- Vulkan으로 게임과 메뉴 방향을 보정했습니다. **L3**로 설정을 열고 **SELECT+START**로 종료합니다. EasyCast는 전용 메모리 카드(VMU)와 설정을 사용합니다. 기존 세이브는 전환 전에 백업하세요.
- 시험 기기에서 GPU 6단계 자동 조절을 활성화했습니다. Mali 메뉴 복귀를 감지하고 2초 뒤 원래 GPU 정책과 클럭 상한을 복원합니다. CPU 코어 배치는 운영체제가 맡습니다.
- 사용자가 1.5배 해상도에서 부드러운 구동과 게임 목록 복귀를 확인했습니다. 성능은 게임과 장면에 따라 달라집니다.

### 설치

이 릴리스의 .img.xz와 SHA256SUMS를 내려받아 체크섬을 확인하고 SD 전체에 굽습니다. 기록 프로그램이 XZ를 지원하지 않으면 먼저 압축을 풀어 주세요. 기록 대상 SD의 기존 내용은 지워집니다.

**첫 설치는 부팅 이미지 뒤 검정화면이 보여도 정상입니다. 약 5분 기다리면 SHARE 자동 확장·설정 설치 중 한두 번 재부팅한 뒤 메뉴가 표시됩니다. 전원을 유지한 채 완료될 때까지 기다려 주세요.**

새턴 스탠드얼론 설정 메뉴: **L3(왼쪽 아날로그 스틱 클릭)**.

밝기는 **SELECT를 누른 채 볼륨 +/−**, PPSSPP 종료는 **SELECT+START 약 1초**입니다. 상단의 HOME키를 이용한 에뮬레이터 종료는 RetroArch에서 작동하며 PPSSPP에서는 비활성화되어 있습니다. 게임 ROM은 포함하지 않습니다. ZRAM 복구는 BOOT의 `ACTIONPI_ZRAM` 안에 이름이 `DISABLED`인 빈 파일을 만들면 됩니다.

### 검증 범위와 기술 문서

[EasyCast 이식 자료](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/src/easycast/README.ko.md)

실기에서 임시 코어 등록으로 게임 화면·SELECT+START·종료 코드 0·GPU 설정 복원을 확인했습니다. 6단계 활성화 로그를 확인했고 클럭 전환 횟수는 측정하지 않았습니다. 최종 이미지의 새 SD 설치와 재부팅 후 항목 표시는 실기 확인 전입니다.

- [작업 이력](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/docs/HISTORY.ko.md)
- [작동 구조](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/docs/ARCHITECTURE.ko.md)
- [빌드·이미지 제작](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/docs/BUILD.ko.md)
- [공개 파일](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/docs/PUBLIC_FILES.ko.md)
- [출처·라이선스](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/docs/SOURCES_AND_LICENSES.ko.md)
- [설치 안내](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/docs/RELEASE.ko.md)
- [검증 범위](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/docs/TESTING.ko.md)

보드 구성은 상위 Knulli의 [Action Pi 보드 설정](https://github.com/knulli-cfw/knulli-linux/tree/knulli-main/board/allwinner/a527/helegany-action-pi)을 기반으로 했습니다. 기존 이미지를 수정한 배포판이며 모든 구성요소를 소스에서 완전히 재빌드한 펌웨어는 아닙니다.

압축 해제 IMG: 6,069,178,368바이트. SHA256: c49f2bfbdbfdf9f6a132666342ff5db644753479981ec268d3c4490a31db41d1.

야바산시로 소스·빌드 자료: [src/saturn-standalone](https://github.com/pikachu220v/actionpi-knulli/tree/v1.0.10/src/saturn-standalone). 정확히 대응하는 전체 수정 소스 묶음을 릴리스에 첨부했습니다.

Flycast standalone full source and build notes: [src/flycast-standalone-vulkan](https://github.com/pikachu220v/actionpi-knulli/tree/v1.0.10/src/flycast-standalone-vulkan). The corresponding full source asset is attached to this release.
