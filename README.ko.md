# Travel Journal Studio · AI로 여행 일정표와 디지털 여행 다이어리 만들기

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **한국어** · [Français](README.fr.md) · [Español](README.es.md)

**Travel Journal Studio**는 Codex처럼 로컬 스킬을 지원하는 AI 도우미용 오픈 소스 스킬입니다. 가고 싶은 곳을 적은 메모나 일정표, 여행 안내 PDF를 바탕으로 모바일과 PC에서 볼 수 있는 일러스트 여행 다이어리 웹사이트를 만듭니다.

집에서는 두 페이지를 펼쳐 하루 동선을 살펴보고, 여행 중에는 휴대폰에서 지도를 눌러 다음 목적지와 점심 후보를 확인하세요.

[Codex에 설치하기](#install) · [Python 3로 데모 실행하기](#demo) · [FAQ](#faq)

## 일본 간사이 7박 8일 예시

![교토 여행 동선과 날짜 탭이 있는 양면 다이어리](docs/screenshots/kansai-desktop.webp)

2030년 1월 3일부터 10일까지의 가상 여행을 담은 중국어 데모입니다. 날짜를 선택하면 시간대별 일정, 맛집 후보와 예상 걸음 수가 나옵니다. 장소를 눌러 상세 카드를 열거나 실제 지도로 전환할 수 있습니다.

<img src="docs/screenshots/kansai-mobile.webp" width="320" alt="오사카 지도와 날짜 선택 메뉴가 있는 모바일 화면" />

<a id="install"></a>
## Codex에 설치하기

처음 설치할 때는 Git으로 아래 명령을 실행한 뒤 클라이언트를 다시 여세요. 폴더가 이미 있다면 업데이트 전에 로컬 변경 사항을 확인하세요.

```bash
git clone https://github.com/Naissy/travel-journal-studio-public.git ~/.codex/skills/travel-journal-studio
```

### 일정표나 메모로 시작하는 요청 예시

> $travel-journal-studio 2027년 4월 5일부터 9일까지 친구와 둘이 교토와 오사카에 가요. 정원과 작은 카페를 좋아해요. 첨부한 일정표에서 예약된 일정은 유지하고 시간이 겹치면 알려 주세요. 먼저 하루만 일러스트 지도와 누르면 열리는 장소 카드가 있는 모바일 여행 다이어리로 만들어 주세요.

<a id="demo"></a>
## Python 3로 데모 실행하기

복제한 저장소의 최상위 폴더에서 실행하면 예시 사이트가 다시 만들어집니다. 나만의 일정을 만들려면 대화에서 스킬을 호출하세요.

```bash
cd ~/.codex/skills/travel-journal-studio
python3 example/studio/build.py
python3 -m http.server 8000 --directory example/site
```

[http://localhost:8000](http://localhost:8000) · 로컬 미리보기를 여세요. 지도 타일과 최신 환율을 불러오려면 인터넷 연결이 필요합니다. 미니 가이드에는 예시 정보가 들어 있습니다.

## 어떤 부분을 바꿀 수 있나요?

- **하루 일정과 이동 속도** — 일정표만 요청하거나 웹사이트까지 만들 수 있습니다. 기본 일정은 현지 시각 오전 9시 출발, 저녁 식사와 이동을 포함해 오후 8시 숙소 복귀입니다. 예약을 바꾸면 시간표와 지도 위치, 장소 카드를 함께 수정해 달라고 하세요.
- **[픽셀 캐릭터](references/traveler-profiles.md)** — 새 캐릭터나 내 모습을 닮은 캐릭터를 선택하거나 생략할 수 있습니다. 사진은 선택 사항입니다. 원하면 여덟 문항에 답해 여행 취향을 그래프로 볼 수 있습니다.
- **[여행지 미니 가이드](references/destination-pocket.md)** — 교통, 결제, 예절, 현지 표현을 출처 및 확인 날짜와 함께 요청하세요. 여러 국가와 통화를 다룰 수 있으며 여행마다 별도로 조사하고 검증합니다.

## FAQ

### 길 안내도 되나요?

데모는 Leaflet과 OpenStreetMap을 사용합니다. 점선은 방문 순서를 나타냅니다. 실시간 위치나 대중교통 길 안내는 별도의 지도 앱을 이용하세요.

![호텔과 관광지 위치가 표시된 지도](docs/screenshots/gps-map.webp)

### 일본 이외의 여행지도 가능한가요?

네. 여행지별 현지 자료와 통화를 지정하세요. 예시의 엔화와 위안화 환산기는 기준일이 표시된 참고 환율을 사용합니다.

<img src="docs/screenshots/pocket-guide.webp" width="650" alt="검색 가능한 미니 가이드와 환율 계산기" />

### 예약과 사이트 공개도 자동인가요?

예약은 별도로 진행합니다. AI 도우미가 편집 가능한 파일을 준비하고 화면을 확인합니다. 사이트를 공개하려면 사용자 승인이 필요합니다. 공개 전에 개인 정보를 삭제하세요.

## 개발 자료 및 라이선스

[SKILL.md](SKILL.md) · [Workflow](references/workflow.md) · [Data contract](references/data-contract.md) · [Performance](references/loading-performance.md) · [Maintenance](references/maintenance.md) · [Contributing](CONTRIBUTING.md)

직접 작성한 코드와 문서에는 [MIT](LICENSE) 라이선스가 적용됩니다. 데모의 일러스트와 가상 인물은 생성된 이미지입니다. 글꼴과 지도 서비스의 조건은 제3자 고지 문서를 참고하세요. [THIRD_PARTY.md](THIRD_PARTY.md)
