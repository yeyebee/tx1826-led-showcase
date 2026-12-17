# ESP32로 구동한 TX1826 LED 패널

밝기와 색상을 고르고, 껐다 켜도 직전 설정이 남는 LED 제어기를 만들었다. 기성 수신 카드가 패널에 보내는 신호를 오실로스코프로 읽어 Arduino Mega에서 한 줄을 켰다. 여러 줄을 함께 구동할 때는 ESP32의 I²S 병렬 출력을 썼다.

**[제작기 읽기](blog-post.md)** · **[시뮬레이터 내려받기](https://github.com/yeyebee/tx1826-led-showcase/raw/refs/heads/main/docs/card.html)** · **[파형과 측정 기록](docs/measurements.md)**

| 9월 9일 · 패널 한 줄 | 9월 11일 · ESP32와 LCD | 9월 14일 · 앞면 버튼 조작 |
| :---: | :---: | :---: |
| [![LED가 세로로 켜진 패널 근접 사진](docs/photos/line.jpg)](docs/photos/line.jpg) | [![청록색 여덟 줄과 ESP32 제어 보드, LCD](docs/photos/cyan.jpg)](docs/photos/cyan.jpg) | [![실제 제어기에서 색상 버튼을 눌러 패널의 색을 바꾸는 짧은 반복 영상](docs/photos/color-cycle.gif)](docs/photos/controller.jpg) |

## 직접 눌러 보기

[시뮬레이터 HTML](docs/card.html)을 저장해 브라우저로 열면 된다. 파일 하나에 필요한 코드와 측정값이 들어 있다. 첫 화면의 `GB 2.3%`와 `G9 0.46 mA`는 [케이스에 넣은 제어기의 LCD](docs/photos/controller.jpg)에서 가져왔다.

[![점등 패널, 모의 LCD와 조작 버튼, B·R·G 파형, 파랑 전류 실험을 한 화면에 배치한 시뮬레이터](docs/card-preview.png)](https://github.com/yeyebee/tx1826-led-showcase/raw/refs/heads/main/docs/card.html)

- **색상**을 누르면 일곱 색이 순서대로 바뀐다. 밝기는 열 단계다. **점등**을 두 번 눌러 같은 색과 밝기로 돌아오는지 볼 수 있다.
- **신호 분석 · 빨강 2.3%**를 고르면 가운데 R에만 `0x0600`이 들어간다. B, R, G와 맨 끝 게인을 눌러 각각의 전송 파형을 비교할 수 있다.
- **게인 0**과 **계조 0**을 번갈아 눌러 보자. 파랑 40개를 시험한 기록에서 전원 전체 전류는 각각 90 mA와 73 mA였다.

## 무엇을 확인했나

| 확인한 항목 | 결과 |
| --- | --- |
| 패널 입력 신호 | 한 비트 720 ns. HIGH가 240 ns면 0, 480 ns면 1 |
| 데이터 순서 | 픽셀마다 B → R → G 각 16비트. 마지막에 채널별 7비트 게인 한 묶음 |
| 병렬 구동 | 한 레인 40개로 시험. 현재 스케치의 기본 출력은 8레인이고 픽셀 수는 별도 설정 |
| 전류 측정 | 파랑만 최대 계조로 켜고 [게인 6개 지점](docs/scope/blue-current.csv)에서 측정 |
| 초기 비교 대상 | [LS9001 원본 캡처](docs/scope/ls9001-ch1.png)는 약 528 ns 주기였다. [두 신호 비교](docs/scope/comparison.svg)에서 TX1826은 측정한 시간으로 그린 논리 파형이다. |

[장치 구성과 검증 범위](docs/measurements.md)에 초기 칩 판별부터 PC 콘솔까지 정리했다. 이 저장소에는 제작기와 오프라인 시연, 선별한 사진과 계측 자료를 담았다. 실제 장치를 구동하는 펌웨어와 PC 실행 파일은 포함하지 않았다.
