# EasyCast · Action Pi v1.0.10

- 드림캐스트 게임별 고급 설정에서 **에뮬레이터 Flycast → 코어 easycast**를 선택하면 EasyCast 스탠드얼론으로 실행됩니다. 기존 Flycast와 코어 선택지도 유지됩니다.
- Vulkan으로 게임과 메뉴 방향을 보정했습니다. **L3**로 설정을 열고 **SELECT+START**로 종료합니다. EasyCast는 전용 메모리 카드(VMU)와 설정을 사용합니다. 기존 세이브는 전환 전에 백업하세요.
- 시험 기기에서 GPU 6단계 자동 조절을 활성화했습니다. Mali 메뉴 복귀를 감지하고 2초 뒤 원래 GPU 정책과 클럭 상한을 복원합니다. CPU 코어 배치는 운영체제가 맡습니다.
- 사용자가 1.5배 해상도에서 부드러운 구동과 게임 목록 복귀를 확인했습니다. 성능은 게임과 장면에 따라 달라집니다.

릴리스의 EasyCast 전체 소스를 풀고 release110/recipes/configure.sh와 툴체인 파일의 경로를 PC에 맞춰 수정하세요. 압축 해제한 최상위 폴더에서 Linux ARM64 GCC 13.3.1, CMake 3.31, SDL2, curl 헤더와 ARM64 libcurl을 사용합니다. 대상 SDK 라이브러리는 따로 준비하세요. 수정 소스와 의존성 소스를 묶었습니다. 기존 액션파이 Vulkan 회전 로더를 사용하며 전용 프로필은 /userdata/system/easycast에 저장됩니다. 메뉴 복귀가 지연되면 제한 시간 뒤 GPU 복원을 시도합니다. 설치 전 설정과 세이브를 백업하세요.

[EasyCast 0.3.3](https://github.com/artmanul7/easycast/commit/5b5982c1a944b2e35f7f189901ffd47ee6c14c28) · [Flycast](https://github.com/flyinghead/flycast) · [GPL source / 전체 소스](https://github.com/pikachu220v/actionpi-knulli/releases/download/v1.0.10/easycast-v1.0.10-sources.tar.xz)
