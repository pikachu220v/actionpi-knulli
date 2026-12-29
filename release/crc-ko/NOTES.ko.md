# 한국 사용자용 · CRC 무시 코어 적용판 v1.0.10

한글 패치 아케이드 게임용 FBNeo·MAME2003 Plus CRC 무시 코어가 필요한 분을 위한 별도 배포판입니다. 기본 배포판과 이미지·체크섬을 분리했습니다.

CRC 무시 코어는 **[dsno님 자료](https://dsno.tistory.com/m/)**를 사용했습니다. 이번 버전에서 두 코어 바이너리는 변경하지 않았습니다.

## v1.0.10 수정 내역

- 드림캐스트 게임별 고급 설정에서 **에뮬레이터 Flycast → 코어 easycast**를 선택하면 EasyCast 스탠드얼론으로 실행됩니다. 기존 Flycast와 코어 선택지도 유지됩니다.
- Vulkan으로 게임과 메뉴 방향을 보정했습니다. **L3**로 설정을 열고 **SELECT+START**로 종료합니다. EasyCast는 전용 메모리 카드(VMU)와 설정을 사용합니다. 기존 세이브는 전환 전에 백업하세요.
- 시험 기기에서 GPU 6단계 자동 조절을 활성화했습니다. Mali 메뉴 복귀를 감지하고 2초 뒤 원래 GPU 정책과 클럭 상한을 복원합니다. CPU 코어 배치는 운영체제가 맡습니다.
- 사용자가 1.5배 해상도에서 부드러운 구동과 게임 목록 복귀를 확인했습니다. 성능은 게임과 장면에 따라 달라집니다.

## 설치와 사용

이 릴리스의 .img.xz와 SHA256SUMS를 내려받아 체크섬을 확인하고 SD 전체에 기록합니다. 필요하면 XZ를 먼저 풀어 주세요. 대상 SD의 기존 내용은 지워집니다.

**첫 설치 시 부팅 이미지 이후 검정화면이 보여도 약 5분 기다려 주세요. 자동 확장·설정 적용으로 한두 번 재부팅한 뒤 메뉴가 표시됩니다. 완료될 때까지 전원을 유지하세요.**

새턴 스탠드얼론 메뉴: **L3(왼쪽 스틱 클릭)**.

밝기: SELECT+볼륨 +/−. PPSSPP 종료: SELECT+START 약 1초. 상단의 HOME키를 이용한 에뮬레이터 종료는 RetroArch에서 작동하고 PPSSPP에서는 비활성화되어 있습니다. 게임 ROM은 포함하지 않습니다. ZRAM 복구는 BOOT의 `ACTIONPI_ZRAM` 폴더에 `DISABLED`라는 빈 파일을 만들면 됩니다.

## 확인 범위와 출처

[EasyCast 이식 자료](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/src/easycast/README.ko.md)

실기에서 임시 코어 등록으로 게임 화면·SELECT+START·종료 코드 0·GPU 설정 복원을 확인했습니다. 6단계 활성화 로그를 확인했고 클럭 전환 횟수는 측정하지 않았습니다. 최종 이미지의 새 SD 설치와 재부팅 후 항목 표시는 실기 확인 전입니다.

제공된 두 코어와 자동 연결은 기존 확인 결과를 유지하며 새 이미지에서 코어 해시 동일성을 확인했습니다. 정확히 일치하는 수정 코어 소스와 CRC 패치는 제공받지 못했으며 상위 소스 링크를 정확한 대응 소스로 주장하지 않습니다.

- [CRC판 상세 안내](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/docs/CRC_KOREAN.ko.md)
- [작업 이력](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/docs/HISTORY.ko.md)
- [작동 구조](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/docs/ARCHITECTURE.ko.md)
- [빌드·이미지 제작](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/docs/BUILD.ko.md)
- [공개 파일](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/docs/PUBLIC_FILES.ko.md)
- [출처·라이선스](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/docs/SOURCES_AND_LICENSES.ko.md)
- [설치 안내](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/docs/RELEASE.ko.md)
- [검증 범위](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/docs/TESTING.ko.md)

압축 해제 IMG: 6,069,178,368바이트. SHA256: bb8d174981e89582e842b86c2a45ff884a37d953ebb2f70432c391c04a34c9ba. CRC판 전용 체크섬을 사용하세요.

BennuGD는 별도로 제공받은 코어이며 dsno님 출처 표기는 FBNeo·MAME CRC 무시 코어에만 해당합니다. BennuGD의 정확한 대응 소스·빌드 정보는 제공받지 못했습니다.

Flycast 대응 소스: [일반판의 flycast-v1.0.6-sources.tar](https://github.com/pikachu220v/actionpi-knulli/releases/download/v1.0.10/flycast-v1.0.6-sources.tar). 펌웨어 이미지가 아닌 소스 묶음입니다.

야바산시로 소스·빌드 자료: [src/saturn-standalone](https://github.com/pikachu220v/actionpi-knulli/tree/v1.0.10/src/saturn-standalone). 정확히 대응하는 전체 수정 소스 묶음을 릴리스에 첨부했습니다.

Flycast 스탠드얼론 전체 소스·빌드 자료: [한국어 안내](https://github.com/pikachu220v/actionpi-knulli/blob/v1.0.10/src/flycast-standalone-vulkan/README.ko.md). 대응 전체 소스는 릴리스에 첨부합니다.
