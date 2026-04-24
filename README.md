# Band 9 Watchface Resource Set

Xiaomi Smart Band 9 커스텀 워치페이스 리소스 세트입니다.

## 레이아웃

```
[        BATTERY 85%         ]  <- 배터리 퍼센트 (상단)
[      04/24 FRI  (날짜)      ]  <- 날짜 + 요일
[           12                ]  <- 시 (HH)
[           34                ]  <- 분 (MM)
[           56                ]  <- 초 (SS)
[         STEPS 12345         ]  <- 걸음 수 (하단)
```

## 폴더 구조

```
band9_set/
├── layout_preview_band9_192x490.png
├── layout_preview_active_172x320.png
├── digits_large_mint/       # 시/분/초용 (민트색)
│   ├── 0.png ~ 9.png
│   ├── minus.png
│   └── percent.png
└── digits_small_gray/       # 배터리/걸음수용 (회색)
    ├── 0.png ~ 9.png
    ├── minus.png
    └── percent.png
```

## 색상

- 배경: `#000000` (검정)
- 메인 (시/분/초): `#00FFC8` (민트/시안)
- 서브 (배터리/날짜/걸음): `#B4B4B4` (밝은 회색)

## 해상도

- Smart Band 9: 192 x 490
- Smart Band 9 Active: 172 x 320

## EasyFace / Mi Create 사용법

1. 시/분/초(NumberDisplay) → `digits_large_mint` 폴더 이미지 연결
2. 배터리/걸음수(NumberDisplay) → `digits_small_gray` 폴더 이미지 연결
3. 날짜/요일 → Date 위젯 + Day of week 아이콘 사용
4. 배경 이미지 → `Image` 위젯에 설정

## 생성 방법

```bash
pip install pillow
python generate_assets.py
```

 ZIP 파일은 `band9_full_set.zip` 에서 다운로드 가능합니다.
