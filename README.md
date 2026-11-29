**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 보건통계 연구실 (health_stats_lab)

보건통계를 비전공 독자가 끝까지 읽을 수 있게 만드는 연구실 해설 대시보드 시리즈입니다. 각 편은 **외부 라이브러리 없는 단일 HTML 파일**이고, 더블클릭하면 바로 열립니다.

글 · 안상선 ([소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (주)M-Robo 대표

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [바로 보기](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [바로 보기](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [바로 보기](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [바로 보기](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [바로 보기](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [바로 보기](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [바로 보기](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## 목차

| 번호 | 제목 | 분야 | 파일 |
|---|---|---|---|
| 01 | 신약은 어떤 숫자로 허가받는가 — 임상시험의 통계와 AI | 통계학(주) · 인공지능(보조) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.html) |

## 01편 구성

전임상부터 허가 후 4상까지의 관문을 곱셈 구조로 보고, 통과·탈락을 가르는 통계 판정 규칙을 익힌 다음, 분산을 모르는 작은 표본의 평균을 직접 계산해 봅니다. 마지막으로 AI를 넣으면 어느 자리가 단순해지고 어느 자리가 그대로 남는지를 가릅니다.

| 단계 | 다루는 것 | 직접 만지는 모형 |
|---|---|---|
| ① | 신약 개발과 임상시험의 전 과정 | 관문 통과 모형 — 후보가 어디서 줄어드나 |
| ② | 임상에서의 통계적 가설검정, 사건 수 기반 설계 | 판정 모형 — 효과 크기와 표본 수 |
| ③ | 분산을 모르는 작은 표본의 평균 추정 (t 분포 95% 신뢰구간) | 고리 던지기 모형 — 같은 방법으로 100번 추정 |
| ④ | 하위집단 함정·바탕 비율, 라벨 없는 탐색 | 다트 모형 · 서열 지도 모형 · 가린 자리 복원 모형 |
| ⑤ | 사전 정보 봉인 검증, AI 도입 단계별 분석 | 봉인 채점 모형 |

- 대결 주제: “팬데믹 초기 정보만으로 회피 변이를 앞서 지목할 수 있나” → 결과 **C(조건부)**, 판정 보류
- 페이지 끝에 검색 가능한 **지식 색인**(점 56개·관계 66개)과 **온톨로지·서지 꾸러미**(12개 파일 ZIP) 포함

## 숫자를 읽는 규칙

- 화면의 모의실험 수치는 모두 **시드를 고정한 설명용 모형**이며 실제 측정값이 아닙니다. 캔버스마다 `설명용 모형 · 실제 데이터 아님` 표시가 붙습니다.
- 문헌에서 가져온 수치만 각주 번호가 붙고, 바닥글 출처 표에 원문 링크가 있습니다.
- ③단계 예시는 Pagano·Gauvreau, *Principles of Biostatistics* 2판(Duxbury, 2000) 신뢰구간 장의 ‘Antacids and plasma aluminum level’ 예제이며, 단위 µg/L도 원 예제의 단위입니다.
- 참고문헌은 12건이고, 2차 자료는 기업 사례 자료 1건뿐입니다(각주에 그렇게 적었습니다). 나머지는 학술지 논문·기관 공식 글·교재입니다.
- 이 저장소의 자료는 교육용이며 의학적 판단이나 투자 판단의 근거가 아닙니다.

## 파일

| 파일 | 내용 |
|---|---|
| `01_clinical_stats_ai.html` | 01편 본문 (단일 HTML, 외부 요청은 글꼴 하나) |
| `IMG_01_clinical_stats_ai.md` | 이미지 제작 명세서 — 새로 그릴 그림 3장의 프롬프트와 반영 절차 |
| `COVER_01_clinical_stats_ai.md` | 글 표지 지시문 (한국어 지시 + 영어 프롬프트 + 받은 뒤 점검 목록) |
| `cover_manifest.json` | 표지·장면 그림, 온톨로지 위치, 번역 언어 현황 |
| `docs/REVIEW_01_personas.md` | 페르소나 여섯 명 검수 결과와 반영 기록 |
| `assets/img/` | 표지·배경·아웃트로 그림과 썸네일·공유 미리보기 |
| `index.html` | 임시 안내 — 01편으로 이동. 2편이 생기면 목차 페이지로 교체합니다 |

## 그림

| 키 | 크기 | 자리 |
|---|---|---|
| `cover_01` | 1920×1080 | 글 표지 — 고리 던지기(말뚝은 고정, 고리가 움직인다) |
| `bg_01` | 1920×720 | 히어로 뒤 배경 (인물 없음) |
| `sc_01_outro` | 1200×800 | 아웃트로 — 칠판에 길이가 다른 막대 두 개뿐 |
| `cover_01_thumb` | 600×400 | 목차 썸네일 |
| `cover_01_og` | 1200×630 | 공유 미리보기 |

세 장 모두 16비트 RPG 픽셀아트로 제작했습니다. 그림은 `assets/img/`에 WebP(합계 약 574 KB)로 두고 HTML에서 상대 경로로 부릅니다 — HTML과 `assets/` 폴더는 함께 옮겨야 합니다. 그림을 불러오지 못하면 설명이 담긴 대체 상자가 대신 나타나므로 페이지 기능에는 영향이 없습니다. 캐릭터 표정 16종은 캐릭터 팩에서 뽑아 HTML 안에 내장했습니다(96px, 약 86 KB).

## 점검 기록

| 항목 | 결과 |
|---|---|
| 콘솔 오류 | 0 |
| 외부 요청 | 글꼴(IBM Plex Sans KR) 하나 |
| 브라우저 저장소 | 사용 0 |
| 데이터 블록 | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` 모두 파싱 통과 · 점 56·관계 66 · 끊긴 관계 0 · 고립 점 0 |
| 꾸러미 ZIP | 통과 — 12개 파일, 압축 검사 이상 없음 |
| 그림 불러오기 | 통과 — 390·1280px에서 세 장 모두 정상 표시 |
| 390px 가로 넘침 | 통과 — 실제 Chrome에서 `scrollWidth === 390`, 넘치는 요소 0개 (1280·768px도 넘침 없음) |
| 페르소나 평가 | 여섯 명 평균 **4.33** / 5.0 (반영 전 3.25 → 1차 3.92 → 2차 4.33) |

## 라이선스

문서와 코드는 저자에게 문의해 주세요. **캐릭터(박사·조수 하루·초파리 연구원·주판봇)의 이름·설정·그림은 저작권자 안상선에게 있으며 허락 없이 사용할 수 없습니다.**

기준 시점 2026-11-20

---

<a id="en"></a>

# Health Statistics Lab (health_stats_lab)

This is a series of lab commentary dashboards that make health statistics readable to non-specialists from start to finish. Each installment is a **single HTML file with no external libraries**, and opens with a double-click.

Written by Ahn Sangsun ([About](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · CEO, M-Robo Inc.

## Language

This series is available in the original Korean and in six translations.

- To choose: pick from the 🌐 language selector at the top of the page, or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, you are moved to that language version. If you arrive via a translated URL, it opens as-is.
- Append `?lang=en` (or similar) to the URL to open directly in that language.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Contents

| No. | Title | Field | Files |
|---|---|---|---|
| 01 | Does a new drug get approved by which numbers? — Statistics and AI in clinical trials | Statistics (lead) · Artificial intelligence (support) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.en.html) |

## Installment 01 contents

From preclinical work through post-marketing Phase 4, we treat the hurdles as a multiplication structure, learn the statistical decision rules that separate pass from fail, then compute by hand the mean of a small sample with unknown variance. Finally, when AI is added, we identify which steps become simpler and which remain unchanged.

| Stage | What it covers | Interactive model |
|---|---|---|
| ① | The whole process of drug development and clinical trials | Gate-passing model — where do candidates get reduced? |
| ② | Statistical hypothesis testing in clinical settings; design based on the number of events | Decision model — effect size and sample size |
| ③ | Estimating the mean of a small sample with unknown variance (t-distribution 95% confidence interval) | Ring-toss model — estimating 100 times with the same method |
| ④ | Subgroup traps, base rates, exploration without labels | Dart model · ranking map model · masked-position reconstruction model |
| ⑤ | Sealed verification of prior information; step-by-step analysis of AI adoption | Sealed scoring model |

- Showdown topic: "Can one pick out evasive variants early using only information from the start of a pandemic?" → Result **C (conditional)**, verdict withheld
- At the end of the page: a searchable **knowledge index** (56 points, 66 relations) and an **ontology & bibliography package** (ZIP of 12 files)

## How to read the numbers

- All simulation figures on screen are **illustrative models with fixed seeds**, not actual measurements. Each canvas is labeled `Illustrative model · not real data`.
- Only figures taken from the literature carry footnote numbers, and the source table in the footer links to the originals.
- The step ③ example is the "Antacids and plasma aluminum level" example from the confidence-interval chapter of Pagano & Gauvreau, *Principles of Biostatistics* (2nd ed., Duxbury, 2000); the unit µg/L is also the original example's unit.
- There are 12 references; only one is secondary material — a corporate case study (noted as such in the footnotes). The rest are journal articles, official institutional publications, and textbooks.
- The materials in this repository are for education and are not a basis for medical or investment decisions.

## Files

| Files | Content |
|---|---|
| `01_clinical_stats_ai.html` | Installment 01 body (single HTML; one external request for a font) |
| `IMG_01_clinical_stats_ai.md` | Image production spec — prompts for the three new illustrations and the integration steps |
| `COVER_01_clinical_stats_ai.md` | Cover prompt for the article (Korean instructions + English prompt + checklist after receiving) |
| `cover_manifest.json` | Cover and scene illustrations, ontology placement, translation language status |
| `docs/REVIEW_01_personas.md` | Review results and change log from six personas |
| `assets/img/` | Illustrations for cover, background, and outro, plus thumbnail and share preview |
| `index.html` | Temporary notice — go to installment 01. When installment 2 exists, this will be replaced by a contents page |

## Figure

| Key | Size | Placement |
|---|---|---|
| `cover_01` | 1920×1080 | Article cover — ring toss (peg is fixed, ring moves) |
| `bg_01` | 1920×720 | Background behind hero (no figures) |
| `sc_01_outro` | 1200×800 | Outro — just two bars of different length on a chalkboard |
| `cover_01_thumb` | 600×400 | Contents thumbnail |
| `cover_01_og` | 1200×630 | Share preview |

All three images were made as 16-bit RPG pixel art. The pictures are placed as WebP in `assets/img/` (about 574 KB total) and referenced by relative path from the HTML — the HTML and the `assets/` folder must be moved together. If an image fails to load, a fallback box with a description appears in its place, so page functionality is unaffected. The 16 character expressions were extracted from the character pack and embedded in the HTML (96px, about 86 KB).

## Check log

| Item | Result |
|---|---|
| Console errors | 0 |
| External requests | One font (IBM Plex Sans KR) |
| Browser storage | Used: 0 |
| Data blocks | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` all parse successfully · 56 points · 66 relations · 0 broken relations · 0 isolated points |
| Package ZIP | Pass — 12 files, archive check clean |
| Image loading | Pass — all three images display correctly at 390 and 1280px |
| 390px horizontal overflow | Pass — in actual Chrome `scrollWidth === 390`, 0 overflowing elements (no overflow at 1280 or 768px either) |
| Persona review | Average of six people **4.33** / 5.0 (before changes 3.25 → 1st round 3.92 → 2nd round 4.33) |

## License

Please contact the author about the documents and code. **The names, settings, and illustrations of the characters (the Doctor, the assistant Haru, the Fruit Fly Researcher, and AbaBot) belong to the rights holder, Ahn Sangsun, and may not be used without permission.**

As of 2026-11-20

---

<a id="zh"></a>

# 卫生统计研究室 (health_stats_lab)

这是一套研究室解读仪表板系列，让非专业读者也能读完卫生统计内容。每一篇都是**无需外部库的单一 HTML 文件**，双击即可打开。

撰文 · 安尚善（[简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)） · (株)M-Robo 代表

## 语言

本系列提供韩文原版及 6 种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次进入韩文页面时，若浏览器语言受支持，则会切换到对应语言版本。通过译文地址进入则直接打开。
- 在地址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## 目录

| 编号 | 标题 | 领域 | 文件 |
|---|---|---|---|
| 01 | 新药凭什么数字获批 — 临床试验的统计与 AI | 统计学（主）· 人工智能（辅） | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.zh.html) |

## 第 01 篇结构

从临床前到上市后 4 期的各道关卡，以乘法结构看待；学习区分通过与淘汰的统计判定规则；再直接计算事件数少的小样本的均值。最后引入 AI，分辨哪些环节因此变得简单、哪些环节依然保持原样。

| 步骤 | 内容 | 可操作的模型 |
|---|---|---|
| ① | 新药开发与临床试验的全流程 | 关卡通过模型 — 候选在哪里减少 |
| ② | 临床中的统计假设检验，基于事件数的设计 | 判定模型 — 效应量与样本量 |
| ③ | 小样本、方差未知时的均值估计（t 分布 95% 置信区间） | 套圈模型 — 用同一方法重复估计 100 次 |
| ④ | 亚组陷阱与基线率，无标签探索 | 飞镖模型 · 排序地图模型 · 遮字复原模型 |
| ⑤ | 事先信息封存验证，AI 引入各阶段分析 | 封存评分模型 |

- 对决主题：“仅凭疫情初期信息能否提前指认逃逸变异？” → 结果 **C（有条件）**，判定保留
- 页面末尾附有可搜索的**知识索引**（56 个点·66 个关系）以及**本体·文献包**（12 个文件的 ZIP）

## 如何读数字

- 画面中的模拟实验数值均为**固定随机种子的说明用模型**，并非实际测量值。每个画布上都标有 `说明用模型 · 非真实数据` 标记。
- 仅从文献引用的数值带有脚注编号，页脚来源表中提供原文链接。
- ③步示例取自 Pagano·Gauvreau, *Principles of Biostatistics*（第 2 版，Duxbury, 2000）置信区间章节的 “Antacids and plasma aluminum level” 例题，单位 µg/L 也是原例题的单位。
- 参考文献共 12 条，其中二手资料仅 1 条，即企业案例资料（正文脚注中已注明）。其余为学术期刊论文、机构官方文章及教材。
- 本仓库资料仅供教育用途，不作为医学判断或投资判断的依据。

## 文件

| 文件 | 内容 |
|---|---|
| `01_clinical_stats_ai.html` | 第 01 篇正文（单一 HTML，外部请求仅字体一个） |
| `IMG_01_clinical_stats_ai.md` | 图像制作说明书 — 待新绘 3 张图的提示词与采用流程 |
| `COVER_01_clinical_stats_ai.md` | 文章封面指令（韩文指令 + 英文提示词 + 收到后检查清单） |
| `cover_manifest.json` | 封面·场景图、本体位置、译文语言现状 |
| `docs/REVIEW_01_personas.md` | 六位人物角色的审阅结果与修改记录 |
| `assets/img/` | 封面·背景·结尾图及缩略图与分享预览 |
| `index.html` | 临时指引 — 前往第 01 篇。第 2 篇发布后将替换为目录页 |

## 图

| 键 | 尺寸 | 位置 |
|---|---|---|
| `cover_01` | 1920×1080 | 文章封面 — 套圈（桩子固定，圈会移动） |
| `bg_01` | 1920×720 | 首屏背景（无人物） |
| `sc_01_outro` | 1200×800 | 结尾 — 黑板上仅有两根长度不同的棍 |
| `cover_01_thumb` | 600×400 | 目录缩略图 |
| `cover_01_og` | 1200×630 | 分享预览 |

三张图均以 16 位 RPG 像素画制作。图片以 WebP 格式（合计约 574 KB）存于 `assets/img/`，HTML 通过相对路径调用——HTML 与 `assets/` 文件夹须一同搬移。若图片无法加载，会显示带说明的替代框，不影响页面功能。角色的 16 种表情取自角色包，已内嵌于 HTML 中（96px，约 86 KB）。

## 检查记录

| 项目 | 结果 |
|---|---|
| 控制台错误 | 0 |
| 外部请求 | 字体（IBM Plex Sans KR）一个 |
| 浏览器存储 | 使用 0 |
| 数据块 | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` 全部解析通过 · 点 56·关系 66 · 断开的关系 0 · 孤立点 0 |
| 包 ZIP | 通过 — 12 个文件，压缩检查无异常 |
| 图片加载 | 通过 — 390·1280px 下三张图均正常显示 |
| 390px 横向溢出 | 通过 — 在实际 Chrome 中 `scrollWidth === 390`，溢出元素 0 个（1280·768px 也无溢出） |
| 角色评审 | 六人平均 **4.33** / 5.0（修改前 3.25 → 第一轮 3.92 → 第二轮 4.33） |

## 许可协议

文档与代码请咨询作者。**角色（博士·助手 Haru·果蝇研究员·算盘宝）的名称、设定与图像归版权人安尚善所有，未经许可不得使用。**

截至 2026-11-20

---

<a id="ja"></a>

# 保健統計研究室 (health_stats_lab)

保健統計を非専門の読者が最後まで読めるようにする研究室の解説ダッシュボードシリーズです。各編は**外部ライブラリのない単一HTMLファイル**で、ダブルクリックで直接開けます。

文 · アン・サンソン ([紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (株)M-Robo 代表

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## 目次

| 番号 | タイトル | 分野 | ファイル |
|---|---|---|---|
| 01 | 新薬はどんな数字で承認されるのか — 臨床試験の統計とAI | 統計学(主) · 人工知能(補助) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.ja.html) |

## 01編の構成

前臨床から承認後の第4相までの関門を掛け算の構造として見て、通過・脱落を分ける統計的判定規則を学び、分散の分からない小標本の平均を実際に計算してみます。最後にAIを入れると、どの部分が単純になり、どこがそのまま残るのかを見分けます。

| 段階 | 扱う内容 | 直接いじるモデル |
|---|---|---|
| ① | 新薬開発と臨床試験の全過程 | 関門通過モデル — 候補はどこで減るのか |
| ② | 臨床での統計的仮説検定、事例数に基づく設計 | 判定モデル — 効果サイズと標本数 |
| ③ | 分散の分からない小標本の平均推定 (t分布95%信頼区間) | 輪投げモデル — 同じ方法で100回推定 |
| ④ | 下位集団の罠・基礎比率、ラベルなしの探索 | ダーツモデル · 順序地図モデル · 隠された場所の復元モデル |
| ⑤ | 事前情報の封印検証、AI導入段階ごとの分析 | 封印採点モデル |

- 対決テーマ: 「パンデミック初期の情報だけで回避変異を先に指名できるか」→ 結果 **C(条件付き)**、判定保留
- ページ末尾に検索可能な**知識索引** (点56・関係66) と**オントロジー・書誌パッケージ** (12ファイルのZIP) を収録

## 数字を読む規則

- 画面のシミュレーション数値はすべて**シードを固定した説明用モデル**で、実際の測定値ではありません。キャンバスごとに `説明用モデル・実データではない` の表示が付いています。
- 文献から取った数値だけに脚注番号が付き、末尾の出典表に原文リンクがあります。
- ③段階の例はPagano・Gauvreau, *Principles of Biostatistics* 第2版(Duxbury, 2000)の信頼区間の章にある 'Antacids and plasma aluminum level' の例題で、単位µg/Lも原例題の単位です。
- 参考文献は12件で、二次資料は企業の事例資料1件だけです(脚注にそう書いています)。残りは学術誌の論文・機関の公式文書・教科書です。
- このリポジトリの資料は教育用で、医学的判断や投資判断の根拠ではありません。

## ファイル

| ファイル | 内容 |
|---|---|
| `01_clinical_stats_ai.html` | 01編本文 (単一HTML、外部リクエストはフォント1つ) |
| `IMG_01_clinical_stats_ai.md` | 画像制作仕様書 — 新たに描く絵3枚のプロンプトと反映手順 |
| `COVER_01_clinical_stats_ai.md` | 記事の表紙指示文 (韓国語の指示 + 英語プロンプト + 受け取った後の点検リスト) |
| `cover_manifest.json` | 表紙・場面の絵、オントロジーの位置、翻訳言語の状況 |
| `docs/REVIEW_01_personas.md` | ペルソナ6名の検収結果と反映記録 |
| `assets/img/` | 表紙・背景・アウトロの絵とサムネイル・共有プレビュー |
| `index.html` | 仮の案内 — 01編へ移動。2編ができたら目次ページに置き換えます |

## 図

| キー | サイズ | 位置 |
|---|---|---|
| `cover_01` | 1920×1080 | 記事の表紙 — 輪投げ(杭は固定、輪が動く) |
| `bg_01` | 1920×720 | ヒーローの後ろの背景 (人物なし) |
| `sc_01_outro` | 1200×800 | アウトロ — 黒板に長さの違う棒が2本あるだけ |
| `cover_01_thumb` | 600×400 | 目次のサムネイル |
| `cover_01_og` | 1200×630 | 共有プレビュー |

3枚とも16ビットRPGのドット絵で制作しました。絵は `assets/img/` にWebP(合計約574 KB)で置き、HTMLから相対パスで呼び出しています — HTMLと `assets/` フォルダは一緒に移動する必要があります。絵が読み込めない場合は説明入りの代替ボックスが代わりに表示されるので、ページの機能には影響しません。キャラクターの表情16種はキャラクターパックから抜き出し、HTMLに埋め込みました(96px、約86 KB)。

## 点検記録

| 項目 | 結果 |
|---|---|
| コンソールエラー | 0 |
| 外部リクエスト | フォント(IBM Plex Sans KR) 1つ |
| ブラウザ保存領域 | 使用 0 |
| データブロック | `kg-raw`・`kg-ld`・`refs-csl`・`page-meta` すべて解析OK · 点56・関係66 · 途切れた関係0 · 孤立点0 |
| パッケージZIP | 合格 — 12ファイル、圧縮検査に異常なし |
| 絵の読み込み | 合格 — 390・1280pxで3枚とも正常に表示 |
| 390pxで横あふれ | 合格 — 実際のChromeで `scrollWidth === 390`、あふれる要素0個 (1280・768pxでもあふれなし) |
| ペルソナ評価 | 6名の平均 **4.33** / 5.0 (反映前 3.25 → 1次 3.92 → 2次 4.33) |

## ライセンス

文書とコードは著者にお問い合わせください。**キャラクター(博士・助手ハル・ショウジョウバエ研究員・アバボット)の名前・設定・絵は著作権者のアン・サンソンに帰属し、許可なく使用できません。**

基準時点 2026-11-20

---

<a id="uz"></a>

# Sogʻliqni saqlash statistikasi laboratoriyasi (health_stats_lab)

Sogʻliqni saqlash statistikasini mutaxassis boʻlmagan oʻquvchi oxirigacha oʻqiy oladigan qilib yaratilgan tadqiqot laboratoriyasi sharhlar paneli seriyasi. Har bir qism **tashqi kutubxonasiz yagona HTML fayl** boʻlib, ikki marta bosish bilan ochiladi.

Muallif: Ahn Sangsun ([tanishtiruv](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · M-Robo kompaniyasi rahbari

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi variantda koʻriladi.

- Tanlash: sahifa tepasidagi menyudagi 🌐 til tanlagichida yoki pastki oʻng burchakdagi 🌐 bannerda tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganingizda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtadi. Tarjima manziliga kirsangiz, shu holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Til fayli `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Mundarija

| Raqam | Sarlavha | Soha | Fayllar |
|---|---|---|---|
| 01 | Yangi dori qanday raqamlar bilan ruxsat oladi — klinik sinovlarning statistikasi va sun'iy intellekt | Statistika (asosiy) · sun'iy intellekt (yordamchi) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.uz.html) |

## 01-qism tarkibi

Preklinikadan 4-bosqich klinik kuzatuvgacha boʻlgan toʻsiqlarni koʻpaytirish tuzilmasi sifatida koʻrib chiqamiz, oʻtish va rad etishni ajratadigan statistik qaror qoidasini oʻrganamiz, keyin dispersiyasi nomaʼlum kichik namuna oʻrtachasini oʻzimiz hisoblaymiz. Oxirida sun'iy intellekt qoʻshilganda qaysi bosqich soddalashadi va qaysi biri oʻzgarmay qolishini ajratamiz.

| Bosqich | Nima qilamiz | Qoʻlda sinaladigan model |
|---|---|---|
| ① | Dori ishlab chiqish va klinik sinovlarning butun jarayoni | Toʻsiqdan oʻtish modeli — nomzodlar qayerda kamayadi |
| ② | Klinikada statistik gipoteza sinovi, voqealar soniga asoslangan loyiha | Qaror modeli — effekt kattaligi va namuna soni |
| ③ | Dispersiyasi nomaʼlum kichik namunada oʻrtacha bahosi (t taqsimot, 95% ishonch oraligʻi) | Halqa tashlash modeli — xuddi shu usul bilan 100 marta baholash |
| ④ | Kichik guruh tuzogʻi va asos foizi, belgisiz qidiruv | Nishon modeli · tartib xaritasi modeli · niqoblangan harfni tiklash modeli |
| ⑤ | Oldindan maʼlumotni muhrlangan tekshirish, sun'iy intellekt joriy etish bosqichlarini tahlil qilish | Muhrlangan baholash modeli |

- Bellashuv mavzusi: “Pandemiyaning dastlabki maʼlumoti bilan qochuvchi mutatsiyani oldindan nomlash mumkinmi” → natija **C (shartli)**, hukm kechiktirildi
- Sahifa oxirida qidiriladigan **bilimlar indeksi** (56 nuqta, 66 bogʻlanish) va **ontologiya va bibliografiya toʻplami** (12 fayldan iborat ZIP) mavjud

## Raqamlarni oʻqish qoidasi

- Ekrandagi simulyatsiya raqamlari barchasi **tasodifiy urugʻi qotirilgan tushuntirish modellari** boʻlib, haqiqiy oʻlchov natijalari emas. Har bir kanvada `Tushuntirish modeli · haqiqiy maʼlumot emas` belgisi bor.
- Faqat adabiyotdan olingan raqamlarga izoh raqami qoʻyilgan, pastki manbalar jadvalida asl havolalar bor.
- ③-bosqich misoli Pagano·Gauvreau, *Principles of Biostatistics* 2-nashri (Duxbury, 2000) ishonch oraligʻi bobidagi ‘Antacids and plasma aluminum level’ namunasi, µg/L birligi ham asl namunadagidek.
- Adabiyotlar roʻyxati 12 ta, ikkilamchi manba faqat 1 ta kompaniya keys maʼlumoti (izohda shunday yozilgan). Qolganlari ilmiy jurnal maqolalari, tashkilotlarning rasmiy matnlari va darsliklar.
- Bu omborning maʼlumotlari taʼlim uchun boʻlib, tibbiy yoki investitsion qarorlar uchun asos emas.

## Fayllar

| Fayllar | Mazmun |
|---|---|
| `01_clinical_stats_ai.html` | 01-qism asosiy matni (yagona HTML, tashqi soʻrov — bitta shrift) |
| `IMG_01_clinical_stats_ai.md` | Rasm ishlab chiqarish spetsifikatsiyasi — yangi chiziladigan 3 rasm uchun prompt va joriy etish tartibi |
| `COVER_01_clinical_stats_ai.md` | Maqola muqovasi koʻrsatmasi (koreyscha koʻrsatma + inglizcha prompt + olingandan keyingi tekshiruv roʻyxati) |
| `cover_manifest.json` | Muqova va sahna rasmlari, ontologiyadagi oʻrni, tarjima tillari holati |
| `docs/REVIEW_01_personas.md` | Olti persona tekshiruvi natijalari va joriy etish yozuvi |
| `assets/img/` | Muqova, fon va xulosa rasmlari hamda kichik rasm va ulashish oldindan koʻrinishi |
| `index.html` | Vaqtinchalik xabar — 01-qismga oʻting. 2-qism chiqqanda mundarija sahifasi bilan almashtiriladi |

## Rasm

| Kalit | Oʻlcham | Joy |
|---|---|---|
| `cover_01` | 1920×1080 | Maqola muqovasi — halqa tashlash (qoziq qotirilgan, halqa harakatlanadi) |
| `bg_01` | 1920×720 | Hero ortidagi fon (odam yoʻq) |
| `sc_01_outro` | 1200×800 | Xulosa — doskada uzunligi turli 2 ta chiziq xolos |
| `cover_01_thumb` | 600×400 | Mundarija kichik rasmi |
| `cover_01_og` | 1200×630 | Ulashish oldindan koʻrinishi |

Uchala rasm 16-bit RPG piksel-artda ishlangan. Rasmlar `assets/img/` ichida WebP (jami taxminan 574 KB) holda saqlanadi va HTMLda nisbiy yoʻl bilan chaqiriladi — HTML va `assets/` papkasi birga koʻchirilishi kerak. Rasm yuklanmasa, oʻrniga tavsifli oʻrin koʻrinadi, sahifa ishlashiga taʼsir qilmaydi. Qahramon mimikasining 16 varianti personajlar paketidan olinib HTML ichiga joylashtirilgan (96px, taxminan 86 KB).

## Tekshiruv yozuvi

| Band | Natija |
|---|---|
| Konsol xatolari | 0 |
| Tashqi soʻrovlar | Shrift (IBM Plex Sans KR) bitta |
| Brauzer xotirasi | Foydalanilmaydi (0) |
| Maʼlumot bloklari | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` barchasi parsing oʻtdi · nuqta 56·bogʻlanish 66 · uzilgan bogʻlanish 0 · yakka nuqta 0 |
| ZIP toʻplam | Oʻtdi — 12 fayl, arxiv tekshiruvida xato yoʻq |
| Rasmlarni yuklash | Oʻtdi — 390 va 1280px da uchala rasm ham toʻgʻri koʻrinadi |
| 390px da gorizontal chiqib ketish | Oʻtdi — haqiqiy Chrome da `scrollWidth === 390`, chiqib ketgan element 0 ta (1280 va 768px da ham chiqish yoʻq) |
| Persona bahosi | Olti kishi oʻrtachasi **4.33** / 5.0 (tuzatishdan oldin 3.25 → 1-tur 3.92 → 2-tur 4.33) |

## Litsenziya

Hujjat va kod uchun muallifga murojaat qiling. **Personajlar (doktor, yordamchi Haru, drosophila tadqiqotchisi, AbaBot) nomi, sozlamasi va rasmlari muallif Ahn Sangsunga tegishli va ruxsatsiz ishlatilishi mumkin emas.**

Hisob sanasi 2026-11-20

---

<a id="ru"></a>

# Лаборатория статистики здоровья (health_stats_lab)

Серия исследовательских панелей объяснений, которая помогает читателю без специальной подготовки дочитать статистику здоровья до конца. Каждый выпуск — **один HTML-файл без внешних библиотек**, открывается двойным щелчком.

Текст · Ан Сансун ([о себе](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · генеральный директор M-Robo

## Язык

Эта серия доступна на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 языка или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом заходе на корейскую страницу, если язык браузера поддерживается, страница перейдёт на соответствующую языковую версию. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы открыть сразу на нужном языке, добавьте к адресу что-то вроде `?lang=en`.
- Имя языкового файла имеет вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Оглавление

| Номер | Название | Область | Файлы |
|---|---|---|---|
| 01 | Какими числами одобряют новый препарат — статистика клинических испытаний и ИИ | Статистика (основа) · искусственный интеллект (вспомогательно) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.ru.html) |

## Состав выпуска 01

Рассматриваем этапы от доклинических исследований до постмаркетингового наблюдения фазы 4 как произведение вероятностей, изучаем статистические правила, по которым решается прохождение и отсев, затем сами вычисляем среднее по малой выборке с неизвестной дисперсией. В конце добавляем ИИ и выясняем, на каких этапах он упрощает работу, а где ничего не меняется.

| Этап | Что разбираем | Модель, с которой можно работать |
|---|---|---|
| ① | Весь путь разработки лекарства и клинических испытаний | Модель прохождения барьеров — где отсеиваются кандидаты |
| ② | Статистическая проверка гипотез в клинике, планирование по числу событий | Модель решения — размер эффекта и размер выборки |
| ③ | Оценка среднего по малой выборке с неизвестной дисперсией (95% доверительный интервал по t-распределению) | Модель бросания колец — 100 оценок тем же методом |
| ④ | Ловушки подгрупп, базовый уровень, поиск без меток | Модель дартса · модель карты порядка · модель восстановления закрытого символа |
| ⑤ | Проверка с запечатанной предварительной информацией, анализ по этапам внедрения ИИ | Модель запечатанной оценки |

- Тема поединка: «Можно ли по начальной информации пандемии заранее указать вариант, уходящий от иммунитета» → итог **C (условно)**, вердикт отложен
- В конце страницы: ищущийся **указатель знаний** (56 точек, 66 связей) и **пакет онтологии и библиографии** (ZIP из 12 файлов)

## Правила чтения чисел

- Все числа модельных экспериментов на экране — **объяснительная модель с фиксированным seed**, а не реальные измерения. На каждом холсте стоит метка `Учебная модель · не реальные данные`.
- Снабжены сносками номера только числа, взятые из литературы; в таблице источников внизу есть ссылки на оригиналы.
- Пример шага ③ — «Antacids and plasma aluminum level» из главы о доверительных интервалах в Pagano и Gauvreau, *Principles of Biostatistics*, 2-е изд. (Duxbury, 2000); единица µg/L тоже из исходного примера.
- В списке 12 источников, из них только 1 вторичный — кейс-материал компании (в сноске так и указано). Остальное — научные статьи, официальные тексты учреждений и учебники.
- Материалы этого репозитория предназначены для обучения и не являются основанием для медицинских или инвестиционных решений.

## Файлы

| Файлы | Содержание |
|---|---|
| `01_clinical_stats_ai.html` | Текст выпуска 01 (один HTML, внешний запрос только для одного шрифта) |
| `IMG_01_clinical_stats_ai.md` | Спецификация иллюстраций — промпты трёх новых рисунков и порядок внедрения |
| `COVER_01_clinical_stats_ai.md` | Инструкция для обложки статьи (инструкция на корейском + промпт на английском + список проверки после получения) |
| `cover_manifest.json` | Обложка и сценические иллюстрации, положение в онтологии, состояние переводов |
| `docs/REVIEW_01_personas.md` | Результаты проверки шестью персонажами и журнал внесённых правок |
| `assets/img/` | Иллюстрации для обложки, фона и концовки, миниатюры и превью для публикации |
| `index.html` | Временная подсказка — переход к выпуску 01. Когда появится выпуск 2, страница оглавления заменит её |

## Рисунок

| Ключ | Размер | Место |
|---|---|---|
| `cover_01` | 1920×1080 | Обложка статьи — бросание колец (колышек неподвижен, кольцо двигается) |
| `bg_01` | 1920×720 | Фон за героем (без людей) |
| `sc_01_outro` | 1200×800 | Концовка — на доске только две палочки разной длины |
| `cover_01_thumb` | 600×400 | Миниатюра в оглавлении |
| `cover_01_og` | 1200×630 | Превью для публикации |

Все три рисунка выполнены в пиксель-арте 16-бит RPG. Рисунки лежат в `assets/img/` в формате WebP (всего около 574 KB), и HTML подгружает их по относительному пути — HTML и папку `assets/` нужно переносить вместе. Если рисунок не загрузился, вместо него появляется блок с описанием, на работу страницы это не влияет. 16 выражений персонажей взяты из набора персонажей и встроены в HTML (96px, около 86 KB).

## Журнал проверок

| Пункт | Результат |
|---|---|
| Ошибки консоли | 0 |
| Внешние запросы | Один шрифт (IBM Plex Sans KR) |
| Хранилище браузера | Не используется (0) |
| Блоки данных | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` все разбираются · 56 точек, 66 связей · разорванных связей 0 · изолированных точек 0 |
| ZIP пакета | Пройдено — 12 файлов, ошибок сжатия нет |
| Загрузка рисунков | Пройдено — все три рисунка отображаются корректно при 390 и 1280px |
| Горизонтальный выход за 390px | Пройдено — в реальном Chrome `scrollWidth === 390`, элементов за пределами 0 (при 1280 и 768px тоже без выхода) |
| Оценка персонажами | Среднее по шести персонажам **4.33** / 5.0 (до правок 3.25 → 1-я правка 3.92 → 2-я правка 4.33) |

## Лицензия

По документам и коду обращайтесь к автору. **Имена, описания и изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот) принадлежат автору Ан Сансуну и не могут использоваться без разрешения.**

Состояние на 2026-11-20

---

<a id="vi"></a>

# Phòng thí nghiệm Thống kê y tế (health_stats_lab)

Đây là loạt bảng điều khiển giải thích của phòng thí nghiệm nhằm giúp người không chuyên đọc hết thống kê y tế. Mỗi phần là **một tệp HTML đơn không cần thư viện ngoài**, nhấp đúp là mở được ngay.

Viết bởi Ahn Sangsun ([giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · Giám đốc điều hành M-Robo

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: dùng ô 🌐 chọn ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Mục lục

| Số | Tiêu đề | Lĩnh vực | Tệp |
|---|---|---|---|
| 01 | Thuốc mới được phê duyệt bằng những con số nào — thống kê thử nghiệm lâm sàng và AI | Thống kê học (chính) · Trí tuệ nhân tạo (hỗ trợ) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.vi.html) |

## Cấu trúc tập 01

Xem các cửa ải từ tiền lâm sàng đến pha 4 sau phê duyệt như một cấu trúc nhân, học các quy tắc phán định thống kê để đạt hay trượt, rồi tự tính trung bình của mẫu nhỏ khi chưa biết phương sai. Cuối cùng, khi đưa AI vào, ta xác định được chỗ nào trở nên đơn giản và chỗ nào vẫn giữ nguyên.

| Giai đoạn | Đối tượng | Mô hình có thể thao tác trực tiếp |
|---|---|---|
| ① | Toàn bộ quy trình phát triển thuốc và thử nghiệm lâm sàng | Mô hình qua cửa — ứng viên giảm ở đâu |
| ② | Kiểm định giả thuyết thống kê trong lâm sàng, thiết kế dựa trên số sự kiện | Mô hình phán định — kích thước hiệu quả và cỡ mẫu |
| ③ | Ước lượng trung bình mẫu nhỏ khi chưa biết phương sai (khoảng tin cậy 95% theo phân phối t) | Mô hình ném vòng — ước lượng 100 lần theo cùng một cách |
| ④ | Bẫy nhóm con, tỷ lệ nền, tìm kiếm không nhãn | Mô hình phi tiêu · mô hình bản đồ trình tự · mô hình khôi phục vị trí bị che |
| ⑤ | Kiểm chứng bịt kín thông tin trước, phân tích từng giai đoạn khi đưa AI vào | Mô hình chấm điểm niêm phong |

- Chủ đề đối đầu: “Có thể nhận diện trước biến thể né tránh chỉ từ thông tin giai đoạn đầu đại dịch không” → kết quả **C (có điều kiện)**, hoãn phán định
- Cuối trang có **chỉ mục tri thức** (56 điểm · 66 quan hệ) có thể tìm kiếm và **gói bản thể học · thư mục** (ZIP 12 tệp)

## Quy tắc đọc số liệu

- Mọi số liệu mô phỏng trên màn hình đều là **mô hình minh họa với seed cố định**, không phải giá trị đo thật. Mỗi canvas đều có nhãn `mô hình minh họa · không phải dữ liệu thật`.
- Chỉ những số lấy từ tài liệu mới có số chú thích, và bảng nguồn ở chân trang có liên kết nguyên văn.
- Ví dụ bước ③ là ví dụ “Antacids and plasma aluminum level” trong chương khoảng tin cậy của Pagano·Gauvreau, *Principles of Biostatistics* ấn bản 2 (Duxbury, 2000), và đơn vị µg/L cũng là đơn vị của ví dụ gốc.
- Tài liệu tham khảo gồm 12 mục, trong đó nguồn thứ cấp chỉ có 1 mục là tài liệu tình huống doanh nghiệp (đã ghi rõ trong chú thích). Phần còn lại là bài báo học thuật, bài công bố chính thức của tổ chức, và giáo trình.
- Tài liệu trong kho này chỉ phục vụ giáo dục và không phải căn cứ cho phán đoán y khoa hay đầu tư.

## Tệp

| Tệp | Nội dung |
|---|---|
| `01_clinical_stats_ai.html` | Tập 01 nội dung (HTML đơn, chỉ một yêu cầu bên ngoài là phông chữ) |
| `IMG_01_clinical_stats_ai.md` | Đặc tả sản xuất hình ảnh — prompt của 3 hình mới cần vẽ và quy trình áp dụng |
| `COVER_01_clinical_stats_ai.md` | Chỉ dẫn ảnh bìa bài (chỉ dẫn tiếng Hàn + prompt tiếng Anh + danh sách kiểm tra sau khi nhận) |
| `cover_manifest.json` | Hình bìa và cảnh, vị trí trong ontology, tình trạng ngôn ngữ bản dịch |
| `docs/REVIEW_01_personas.md` | Kết quả thẩm định của sáu persona và nhật ký áp dụng |
| `assets/img/` | Hình bìa, nền và outro cùng ảnh thu nhỏ và xem trước khi chia sẻ |
| `index.html` | Thông báo tạm — chuyển sang tập 01. Khi có tập 2 sẽ thay bằng trang mục lục |

## Hình

| Khóa | Kích thước | Vị trí |
|---|---|---|
| `cover_01` | 1920×1080 | Ảnh bìa bài — ném vòng (cọc cố định, vòng di chuyển) |
| `bg_01` | 1920×720 | Nền sau hero (không có nhân vật) |
| `sc_01_outro` | 1200×800 | Outro — trên bảng chỉ có hai thanh dài khác nhau |
| `cover_01_thumb` | 600×400 | Ảnh thu nhỏ mục lục |
| `cover_01_og` | 1200×630 | Xem trước khi chia sẻ |

Cả ba hình đều được làm theo phong cách pixel art RPG 16-bit. Hình được đặt ở `assets/img/` dạng WebP (tổng khoảng 574 KB) và HTML gọi bằng đường dẫn tương đối — phải chuyển cả HTML và thư mục `assets/` cùng nhau. Nếu không tải được hình, một khung thay thế có mô tả sẽ hiện ra nên chức năng trang không bị ảnh hưởng. 16 biểu cảm nhân vật được lấy từ bộ nhân vật và nhúng sẵn trong HTML (96px, khoảng 86 KB).

## Ghi chép kiểm tra

| Hạng mục | Kết quả |
|---|---|
| Lỗi console | 0 |
| Yêu cầu bên ngoài | Một phông chữ (IBM Plex Sans KR) |
| Kho lưu trữ trình duyệt | Dùng 0 |
| Khối dữ liệu | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` đều phân tích cú pháp thành công · 56 điểm·66 quan hệ · đứt quan hệ 0 · điểm cô lập 0 |
| Gói ZIP | Đạt — 12 tệp, kiểm tra nén không có lỗi |
| Tải hình | Đạt — cả ba hình hiển thị bình thường ở 390·1280px |
| Tràn ngang 390px | Đạt — trên Chrome thực tế `scrollWidth === 390`, 0 phần tử bị tràn (cũng không tràn ở 1280·768px) |
| Đánh giá persona | Trung bình sáu người **4.33** / 5.0 (trước khi áp dụng 3.25 → lần 1 3.92 → lần 2 4.33) |

## Giấy phép

Về tài liệu và mã nguồn, vui lòng liên hệ tác giả. **Tên, thiết lập và hình của nhân vật (Tiến sĩ·trợ lý Haru·Nhà nghiên cứu Ruồi giấm·AbaBot) thuộc về tác giả Ahn Sangsun và không được sử dụng khi chưa có sự cho phép.**

Thời điểm chuẩn 2026-11-20

---

<a id="en"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Health Statistics Lab (health_stats_lab)

This is a series of lab commentary dashboards that make health statistics readable to non-specialists from start to finish. Each installment is a **single HTML file with no external libraries**, and opens with a double-click.

Written by Ahn Sangsun ([About](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · CEO, M-Robo Inc.

## Language

This series is available in the original Korean and in six translations.

- To choose: pick from the 🌐 language selector at the top of the page, or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, you are moved to that language version. If you arrive via a translated URL, it opens as-is.
- Append `?lang=en` (or similar) to the URL to open directly in that language.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Contents

| No. | Title | Field | Files |
|---|---|---|---|
| 01 | Does a new drug get approved by which numbers? — Statistics and AI in clinical trials | Statistics (lead) · Artificial intelligence (support) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.en.html) |

## Installment 01 contents

From preclinical work through post-marketing Phase 4, we treat the hurdles as a multiplication structure, learn the statistical decision rules that separate pass from fail, then compute by hand the mean of a small sample with unknown variance. Finally, when AI is added, we identify which steps become simpler and which remain unchanged.

| Stage | What it covers | Interactive model |
|---|---|---|
| ① | The whole process of drug development and clinical trials | Gate-passing model — where do candidates get reduced? |
| ② | Statistical hypothesis testing in clinical settings; design based on the number of events | Decision model — effect size and sample size |
| ③ | Estimating the mean of a small sample with unknown variance (t-distribution 95% confidence interval) | Ring-toss model — estimating 100 times with the same method |
| ④ | Subgroup traps, base rates, exploration without labels | Dart model · ranking map model · masked-position reconstruction model |
| ⑤ | Sealed verification of prior information; step-by-step analysis of AI adoption | Sealed scoring model |

- Showdown topic: "Can one pick out evasive variants early using only information from the start of a pandemic?" → Result **C (conditional)**, verdict withheld
- At the end of the page: a searchable **knowledge index** (56 points, 66 relations) and an **ontology & bibliography package** (ZIP of 12 files)

## How to read the numbers

- All simulation figures on screen are **illustrative models with fixed seeds**, not actual measurements. Each canvas is labeled `Illustrative model · not real data`.
- Only figures taken from the literature carry footnote numbers, and the source table in the footer links to the originals.
- The step ③ example is the "Antacids and plasma aluminum level" example from the confidence-interval chapter of Pagano & Gauvreau, *Principles of Biostatistics* (2nd ed., Duxbury, 2000); the unit µg/L is also the original example's unit.
- There are 12 references; only one is secondary material — a corporate case study (noted as such in the footnotes). The rest are journal articles, official institutional publications, and textbooks.
- The materials in this repository are for education and are not a basis for medical or investment decisions.

## Files

| Files | Content |
|---|---|
| `01_clinical_stats_ai.html` | Installment 01 body (single HTML; one external request for a font) |
| `IMG_01_clinical_stats_ai.md` | Image production spec — prompts for the three new illustrations and the integration steps |
| `COVER_01_clinical_stats_ai.md` | Cover prompt for the article (Korean instructions + English prompt + checklist after receiving) |
| `cover_manifest.json` | Cover and scene illustrations, ontology placement, translation language status |
| `docs/REVIEW_01_personas.md` | Review results and change log from six personas |
| `assets/img/` | Illustrations for cover, background, and outro, plus thumbnail and share preview |
| `index.html` | Temporary notice — go to installment 01. When installment 2 exists, this will be replaced by a contents page |

## Figure

| Key | Size | Placement |
|---|---|---|
| `cover_01` | 1920×1080 | Article cover — ring toss (peg is fixed, ring moves) |
| `bg_01` | 1920×720 | Background behind hero (no figures) |
| `sc_01_outro` | 1200×800 | Outro — just two bars of different length on a chalkboard |
| `cover_01_thumb` | 600×400 | Contents thumbnail |
| `cover_01_og` | 1200×630 | Share preview |

All three images were made as 16-bit RPG pixel art. The pictures are placed as WebP in `assets/img/` (about 574 KB total) and referenced by relative path from the HTML — the HTML and the `assets/` folder must be moved together. If an image fails to load, a fallback box with a description appears in its place, so page functionality is unaffected. The 16 character expressions were extracted from the character pack and embedded in the HTML (96px, about 86 KB).

## Check log

| Item | Result |
|---|---|
| Console errors | 0 |
| External requests | One font (IBM Plex Sans KR) |
| Browser storage | Used: 0 |
| Data blocks | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` all parse successfully · 56 points · 66 relations · 0 broken relations · 0 isolated points |
| Package ZIP | Pass — 12 files, archive check clean |
| Image loading | Pass — all three images display correctly at 390 and 1280px |
| 390px horizontal overflow | Pass — in actual Chrome `scrollWidth === 390`, 0 overflowing elements (no overflow at 1280 or 768px either) |
| Persona review | Average of six people **4.33** / 5.0 (before changes 3.25 → 1st round 3.92 → 2nd round 4.33) |

## License

Please contact the author about the documents and code. **The names, settings, and illustrations of the characters (the Doctor, the assistant Haru, the Fruit Fly Researcher, and AbaBot) belong to the rights holder, Ahn Sangsun, and may not be used without permission.**

As of 2026-11-20

---

<a id="en"></a>

# Health Statistics Lab (health_stats_lab)

This is a series of lab commentary dashboards that make health statistics readable to non-specialists from start to finish. Each installment is a **single HTML file with no external libraries**, and opens with a double-click.

Written by Ahn Sangsun ([About](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · CEO, M-Robo Inc.

## Language

This series is available in the original Korean and in six translations.

- To choose: pick from the 🌐 language selector at the top of the page, or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, you are moved to that language version. If you arrive via a translated URL, it opens as-is.
- Append `?lang=en` (or similar) to the URL to open directly in that language.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Contents

| No. | Title | Field | Files |
|---|---|---|---|
| 01 | Does a new drug get approved by which numbers? — Statistics and AI in clinical trials | Statistics (lead) · Artificial intelligence (support) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.en.html) |

## Installment 01 contents

From preclinical work through post-marketing Phase 4, we treat the hurdles as a multiplication structure, learn the statistical decision rules that separate pass from fail, then compute by hand the mean of a small sample with unknown variance. Finally, when AI is added, we identify which steps become simpler and which remain unchanged.

| Stage | What it covers | Interactive model |
|---|---|---|
| ① | The whole process of drug development and clinical trials | Gate-passing model — where do candidates get reduced? |
| ② | Statistical hypothesis testing in clinical settings; design based on the number of events | Decision model — effect size and sample size |
| ③ | Estimating the mean of a small sample with unknown variance (t-distribution 95% confidence interval) | Ring-toss model — estimating 100 times with the same method |
| ④ | Subgroup traps, base rates, exploration without labels | Dart model · ranking map model · masked-position reconstruction model |
| ⑤ | Sealed verification of prior information; step-by-step analysis of AI adoption | Sealed scoring model |

- Showdown topic: "Can one pick out evasive variants early using only information from the start of a pandemic?" → Result **C (conditional)**, verdict withheld
- At the end of the page: a searchable **knowledge index** (56 points, 66 relations) and an **ontology & bibliography package** (ZIP of 12 files)

## How to read the numbers

- All simulation figures on screen are **illustrative models with fixed seeds**, not actual measurements. Each canvas is labeled `Illustrative model · not real data`.
- Only figures taken from the literature carry footnote numbers, and the source table in the footer links to the originals.
- The step ③ example is the "Antacids and plasma aluminum level" example from the confidence-interval chapter of Pagano & Gauvreau, *Principles of Biostatistics* (2nd ed., Duxbury, 2000); the unit µg/L is also the original example's unit.
- There are 12 references; only one is secondary material — a corporate case study (noted as such in the footnotes). The rest are journal articles, official institutional publications, and textbooks.
- The materials in this repository are for education and are not a basis for medical or investment decisions.

## Files

| Files | Content |
|---|---|
| `01_clinical_stats_ai.html` | Installment 01 body (single HTML; one external request for a font) |
| `IMG_01_clinical_stats_ai.md` | Image production spec — prompts for the three new illustrations and the integration steps |
| `COVER_01_clinical_stats_ai.md` | Cover prompt for the article (Korean instructions + English prompt + checklist after receiving) |
| `cover_manifest.json` | Cover and scene illustrations, ontology placement, translation language status |
| `docs/REVIEW_01_personas.md` | Review results and change log from six personas |
| `assets/img/` | Illustrations for cover, background, and outro, plus thumbnail and share preview |
| `index.html` | Temporary notice — go to installment 01. When installment 2 exists, this will be replaced by a contents page |

## Figure

| Key | Size | Placement |
|---|---|---|
| `cover_01` | 1920×1080 | Article cover — ring toss (peg is fixed, ring moves) |
| `bg_01` | 1920×720 | Background behind hero (no figures) |
| `sc_01_outro` | 1200×800 | Outro — just two bars of different length on a chalkboard |
| `cover_01_thumb` | 600×400 | Contents thumbnail |
| `cover_01_og` | 1200×630 | Share preview |

All three images were made as 16-bit RPG pixel art. The pictures are placed as WebP in `assets/img/` (about 574 KB total) and referenced by relative path from the HTML — the HTML and the `assets/` folder must be moved together. If an image fails to load, a fallback box with a description appears in its place, so page functionality is unaffected. The 16 character expressions were extracted from the character pack and embedded in the HTML (96px, about 86 KB).

## Check log

| Item | Result |
|---|---|
| Console errors | 0 |
| External requests | One font (IBM Plex Sans KR) |
| Browser storage | Used: 0 |
| Data blocks | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` all parse successfully · 56 points · 66 relations · 0 broken relations · 0 isolated points |
| Package ZIP | Pass — 12 files, archive check clean |
| Image loading | Pass — all three images display correctly at 390 and 1280px |
| 390px horizontal overflow | Pass — in actual Chrome `scrollWidth === 390`, 0 overflowing elements (no overflow at 1280 or 768px either) |
| Persona review | Average of six people **4.33** / 5.0 (before changes 3.25 → 1st round 3.92 → 2nd round 4.33) |

## License

Please contact the author about the documents and code. **The names, settings, and illustrations of the characters (the Doctor, the assistant Haru, the Fruit Fly Researcher, and AbaBot) belong to the rights holder, Ahn Sangsun, and may not be used without permission.**

As of 2026-11-20

---

<a id="zh"></a>

# 卫生统计研究室 (health_stats_lab)

这是一套研究室解读仪表板系列，让非专业读者也能读完卫生统计内容。每一篇都是**无需外部库的单一 HTML 文件**，双击即可打开。

撰文 · 安尚善（[简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)） · (株)M-Robo 代表

## 语言

本系列提供韩文原版及 6 种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次进入韩文页面时，若浏览器语言受支持，则会切换到对应语言版本。通过译文地址进入则直接打开。
- 在地址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## 目录

| 编号 | 标题 | 领域 | 文件 |
|---|---|---|---|
| 01 | 新药凭什么数字获批 — 临床试验的统计与 AI | 统计学（主）· 人工智能（辅） | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.zh.html) |

## 第 01 篇结构

从临床前到上市后 4 期的各道关卡，以乘法结构看待；学习区分通过与淘汰的统计判定规则；再直接计算事件数少的小样本的均值。最后引入 AI，分辨哪些环节因此变得简单、哪些环节依然保持原样。

| 步骤 | 内容 | 可操作的模型 |
|---|---|---|
| ① | 新药开发与临床试验的全流程 | 关卡通过模型 — 候选在哪里减少 |
| ② | 临床中的统计假设检验，基于事件数的设计 | 判定模型 — 效应量与样本量 |
| ③ | 小样本、方差未知时的均值估计（t 分布 95% 置信区间） | 套圈模型 — 用同一方法重复估计 100 次 |
| ④ | 亚组陷阱与基线率，无标签探索 | 飞镖模型 · 排序地图模型 · 遮字复原模型 |
| ⑤ | 事先信息封存验证，AI 引入各阶段分析 | 封存评分模型 |

- 对决主题：“仅凭疫情初期信息能否提前指认逃逸变异？” → 结果 **C（有条件）**，判定保留
- 页面末尾附有可搜索的**知识索引**（56 个点·66 个关系）以及**本体·文献包**（12 个文件的 ZIP）

## 如何读数字

- 画面中的模拟实验数值均为**固定随机种子的说明用模型**，并非实际测量值。每个画布上都标有 `说明用模型 · 非真实数据` 标记。
- 仅从文献引用的数值带有脚注编号，页脚来源表中提供原文链接。
- ③步示例取自 Pagano·Gauvreau, *Principles of Biostatistics*（第 2 版，Duxbury, 2000）置信区间章节的 “Antacids and plasma aluminum level” 例题，单位 µg/L 也是原例题的单位。
- 参考文献共 12 条，其中二手资料仅 1 条，即企业案例资料（正文脚注中已注明）。其余为学术期刊论文、机构官方文章及教材。
- 本仓库资料仅供教育用途，不作为医学判断或投资判断的依据。

## 文件

| 文件 | 内容 |
|---|---|
| `01_clinical_stats_ai.html` | 第 01 篇正文（单一 HTML，外部请求仅字体一个） |
| `IMG_01_clinical_stats_ai.md` | 图像制作说明书 — 待新绘 3 张图的提示词与采用流程 |
| `COVER_01_clinical_stats_ai.md` | 文章封面指令（韩文指令 + 英文提示词 + 收到后检查清单） |
| `cover_manifest.json` | 封面·场景图、本体位置、译文语言现状 |
| `docs/REVIEW_01_personas.md` | 六位人物角色的审阅结果与修改记录 |
| `assets/img/` | 封面·背景·结尾图及缩略图与分享预览 |
| `index.html` | 临时指引 — 前往第 01 篇。第 2 篇发布后将替换为目录页 |

## 图

| 键 | 尺寸 | 位置 |
|---|---|---|
| `cover_01` | 1920×1080 | 文章封面 — 套圈（桩子固定，圈会移动） |
| `bg_01` | 1920×720 | 首屏背景（无人物） |
| `sc_01_outro` | 1200×800 | 结尾 — 黑板上仅有两根长度不同的棍 |
| `cover_01_thumb` | 600×400 | 目录缩略图 |
| `cover_01_og` | 1200×630 | 分享预览 |

三张图均以 16 位 RPG 像素画制作。图片以 WebP 格式（合计约 574 KB）存于 `assets/img/`，HTML 通过相对路径调用——HTML 与 `assets/` 文件夹须一同搬移。若图片无法加载，会显示带说明的替代框，不影响页面功能。角色的 16 种表情取自角色包，已内嵌于 HTML 中（96px，约 86 KB）。

## 检查记录

| 项目 | 结果 |
|---|---|
| 控制台错误 | 0 |
| 外部请求 | 字体（IBM Plex Sans KR）一个 |
| 浏览器存储 | 使用 0 |
| 数据块 | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` 全部解析通过 · 点 56·关系 66 · 断开的关系 0 · 孤立点 0 |
| 包 ZIP | 通过 — 12 个文件，压缩检查无异常 |
| 图片加载 | 通过 — 390·1280px 下三张图均正常显示 |
| 390px 横向溢出 | 通过 — 在实际 Chrome 中 `scrollWidth === 390`，溢出元素 0 个（1280·768px 也无溢出） |
| 角色评审 | 六人平均 **4.33** / 5.0（修改前 3.25 → 第一轮 3.92 → 第二轮 4.33） |

## 许可协议

文档与代码请咨询作者。**角色（博士·助手 Haru·果蝇研究员·算盘宝）的名称、设定与图像归版权人安尚善所有，未经许可不得使用。**

截至 2026-11-20

---

<a id="ja"></a>

# 保健統計研究室 (health_stats_lab)

保健統計を非専門の読者が最後まで読めるようにする研究室の解説ダッシュボードシリーズです。各編は**外部ライブラリのない単一HTMLファイル**で、ダブルクリックで直接開けます。

文 · アン・サンソン ([紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (株)M-Robo 代表

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## 目次

| 番号 | タイトル | 分野 | ファイル |
|---|---|---|---|
| 01 | 新薬はどんな数字で承認されるのか — 臨床試験の統計とAI | 統計学(主) · 人工知能(補助) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.ja.html) |

## 01編の構成

前臨床から承認後の第4相までの関門を掛け算の構造として見て、通過・脱落を分ける統計的判定規則を学び、分散の分からない小標本の平均を実際に計算してみます。最後にAIを入れると、どの部分が単純になり、どこがそのまま残るのかを見分けます。

| 段階 | 扱う内容 | 直接いじるモデル |
|---|---|---|
| ① | 新薬開発と臨床試験の全過程 | 関門通過モデル — 候補はどこで減るのか |
| ② | 臨床での統計的仮説検定、事例数に基づく設計 | 判定モデル — 効果サイズと標本数 |
| ③ | 分散の分からない小標本の平均推定 (t分布95%信頼区間) | 輪投げモデル — 同じ方法で100回推定 |
| ④ | 下位集団の罠・基礎比率、ラベルなしの探索 | ダーツモデル · 順序地図モデル · 隠された場所の復元モデル |
| ⑤ | 事前情報の封印検証、AI導入段階ごとの分析 | 封印採点モデル |

- 対決テーマ: 「パンデミック初期の情報だけで回避変異を先に指名できるか」→ 結果 **C(条件付き)**、判定保留
- ページ末尾に検索可能な**知識索引** (点56・関係66) と**オントロジー・書誌パッケージ** (12ファイルのZIP) を収録

## 数字を読む規則

- 画面のシミュレーション数値はすべて**シードを固定した説明用モデル**で、実際の測定値ではありません。キャンバスごとに `説明用モデル・実データではない` の表示が付いています。
- 文献から取った数値だけに脚注番号が付き、末尾の出典表に原文リンクがあります。
- ③段階の例はPagano・Gauvreau, *Principles of Biostatistics* 第2版(Duxbury, 2000)の信頼区間の章にある 'Antacids and plasma aluminum level' の例題で、単位µg/Lも原例題の単位です。
- 参考文献は12件で、二次資料は企業の事例資料1件だけです(脚注にそう書いています)。残りは学術誌の論文・機関の公式文書・教科書です。
- このリポジトリの資料は教育用で、医学的判断や投資判断の根拠ではありません。

## ファイル

| ファイル | 内容 |
|---|---|
| `01_clinical_stats_ai.html` | 01編本文 (単一HTML、外部リクエストはフォント1つ) |
| `IMG_01_clinical_stats_ai.md` | 画像制作仕様書 — 新たに描く絵3枚のプロンプトと反映手順 |
| `COVER_01_clinical_stats_ai.md` | 記事の表紙指示文 (韓国語の指示 + 英語プロンプト + 受け取った後の点検リスト) |
| `cover_manifest.json` | 表紙・場面の絵、オントロジーの位置、翻訳言語の状況 |
| `docs/REVIEW_01_personas.md` | ペルソナ6名の検収結果と反映記録 |
| `assets/img/` | 表紙・背景・アウトロの絵とサムネイル・共有プレビュー |
| `index.html` | 仮の案内 — 01編へ移動。2編ができたら目次ページに置き換えます |

## 図

| キー | サイズ | 位置 |
|---|---|---|
| `cover_01` | 1920×1080 | 記事の表紙 — 輪投げ(杭は固定、輪が動く) |
| `bg_01` | 1920×720 | ヒーローの後ろの背景 (人物なし) |
| `sc_01_outro` | 1200×800 | アウトロ — 黒板に長さの違う棒が2本あるだけ |
| `cover_01_thumb` | 600×400 | 目次のサムネイル |
| `cover_01_og` | 1200×630 | 共有プレビュー |

3枚とも16ビットRPGのドット絵で制作しました。絵は `assets/img/` にWebP(合計約574 KB)で置き、HTMLから相対パスで呼び出しています — HTMLと `assets/` フォルダは一緒に移動する必要があります。絵が読み込めない場合は説明入りの代替ボックスが代わりに表示されるので、ページの機能には影響しません。キャラクターの表情16種はキャラクターパックから抜き出し、HTMLに埋め込みました(96px、約86 KB)。

## 点検記録

| 項目 | 結果 |
|---|---|
| コンソールエラー | 0 |
| 外部リクエスト | フォント(IBM Plex Sans KR) 1つ |
| ブラウザ保存領域 | 使用 0 |
| データブロック | `kg-raw`・`kg-ld`・`refs-csl`・`page-meta` すべて解析OK · 点56・関係66 · 途切れた関係0 · 孤立点0 |
| パッケージZIP | 合格 — 12ファイル、圧縮検査に異常なし |
| 絵の読み込み | 合格 — 390・1280pxで3枚とも正常に表示 |
| 390pxで横あふれ | 合格 — 実際のChromeで `scrollWidth === 390`、あふれる要素0個 (1280・768pxでもあふれなし) |
| ペルソナ評価 | 6名の平均 **4.33** / 5.0 (反映前 3.25 → 1次 3.92 → 2次 4.33) |

## ライセンス

文書とコードは著者にお問い合わせください。**キャラクター(博士・助手ハル・ショウジョウバエ研究員・アバボット)の名前・設定・絵は著作権者のアン・サンソンに帰属し、許可なく使用できません。**

基準時点 2026-11-20

---

<a id="uz"></a>

# Sogʻliqni saqlash statistikasi laboratoriyasi (health_stats_lab)

Sogʻliqni saqlash statistikasini mutaxassis boʻlmagan oʻquvchi oxirigacha oʻqiy oladigan qilib yaratilgan tadqiqot laboratoriyasi sharhlar paneli seriyasi. Har bir qism **tashqi kutubxonasiz yagona HTML fayl** boʻlib, ikki marta bosish bilan ochiladi.

Muallif: Ahn Sangsun ([tanishtiruv](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · M-Robo kompaniyasi rahbari

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi variantda koʻriladi.

- Tanlash: sahifa tepasidagi menyudagi 🌐 til tanlagichida yoki pastki oʻng burchakdagi 🌐 bannerda tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganingizda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtadi. Tarjima manziliga kirsangiz, shu holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Til fayli `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Mundarija

| Raqam | Sarlavha | Soha | Fayllar |
|---|---|---|---|
| 01 | Yangi dori qanday raqamlar bilan ruxsat oladi — klinik sinovlarning statistikasi va sun'iy intellekt | Statistika (asosiy) · sun'iy intellekt (yordamchi) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.uz.html) |

## 01-qism tarkibi

Preklinikadan 4-bosqich klinik kuzatuvgacha boʻlgan toʻsiqlarni koʻpaytirish tuzilmasi sifatida koʻrib chiqamiz, oʻtish va rad etishni ajratadigan statistik qaror qoidasini oʻrganamiz, keyin dispersiyasi nomaʼlum kichik namuna oʻrtachasini oʻzimiz hisoblaymiz. Oxirida sun'iy intellekt qoʻshilganda qaysi bosqich soddalashadi va qaysi biri oʻzgarmay qolishini ajratamiz.

| Bosqich | Nima qilamiz | Qoʻlda sinaladigan model |
|---|---|---|
| ① | Dori ishlab chiqish va klinik sinovlarning butun jarayoni | Toʻsiqdan oʻtish modeli — nomzodlar qayerda kamayadi |
| ② | Klinikada statistik gipoteza sinovi, voqealar soniga asoslangan loyiha | Qaror modeli — effekt kattaligi va namuna soni |
| ③ | Dispersiyasi nomaʼlum kichik namunada oʻrtacha bahosi (t taqsimot, 95% ishonch oraligʻi) | Halqa tashlash modeli — xuddi shu usul bilan 100 marta baholash |
| ④ | Kichik guruh tuzogʻi va asos foizi, belgisiz qidiruv | Nishon modeli · tartib xaritasi modeli · niqoblangan harfni tiklash modeli |
| ⑤ | Oldindan maʼlumotni muhrlangan tekshirish, sun'iy intellekt joriy etish bosqichlarini tahlil qilish | Muhrlangan baholash modeli |

- Bellashuv mavzusi: “Pandemiyaning dastlabki maʼlumoti bilan qochuvchi mutatsiyani oldindan nomlash mumkinmi” → natija **C (shartli)**, hukm kechiktirildi
- Sahifa oxirida qidiriladigan **bilimlar indeksi** (56 nuqta, 66 bogʻlanish) va **ontologiya va bibliografiya toʻplami** (12 fayldan iborat ZIP) mavjud

## Raqamlarni oʻqish qoidasi

- Ekrandagi simulyatsiya raqamlari barchasi **tasodifiy urugʻi qotirilgan tushuntirish modellari** boʻlib, haqiqiy oʻlchov natijalari emas. Har bir kanvada `Tushuntirish modeli · haqiqiy maʼlumot emas` belgisi bor.
- Faqat adabiyotdan olingan raqamlarga izoh raqami qoʻyilgan, pastki manbalar jadvalida asl havolalar bor.
- ③-bosqich misoli Pagano·Gauvreau, *Principles of Biostatistics* 2-nashri (Duxbury, 2000) ishonch oraligʻi bobidagi ‘Antacids and plasma aluminum level’ namunasi, µg/L birligi ham asl namunadagidek.
- Adabiyotlar roʻyxati 12 ta, ikkilamchi manba faqat 1 ta kompaniya keys maʼlumoti (izohda shunday yozilgan). Qolganlari ilmiy jurnal maqolalari, tashkilotlarning rasmiy matnlari va darsliklar.
- Bu omborning maʼlumotlari taʼlim uchun boʻlib, tibbiy yoki investitsion qarorlar uchun asos emas.

## Fayllar

| Fayllar | Mazmun |
|---|---|
| `01_clinical_stats_ai.html` | 01-qism asosiy matni (yagona HTML, tashqi soʻrov — bitta shrift) |
| `IMG_01_clinical_stats_ai.md` | Rasm ishlab chiqarish spetsifikatsiyasi — yangi chiziladigan 3 rasm uchun prompt va joriy etish tartibi |
| `COVER_01_clinical_stats_ai.md` | Maqola muqovasi koʻrsatmasi (koreyscha koʻrsatma + inglizcha prompt + olingandan keyingi tekshiruv roʻyxati) |
| `cover_manifest.json` | Muqova va sahna rasmlari, ontologiyadagi oʻrni, tarjima tillari holati |
| `docs/REVIEW_01_personas.md` | Olti persona tekshiruvi natijalari va joriy etish yozuvi |
| `assets/img/` | Muqova, fon va xulosa rasmlari hamda kichik rasm va ulashish oldindan koʻrinishi |
| `index.html` | Vaqtinchalik xabar — 01-qismga oʻting. 2-qism chiqqanda mundarija sahifasi bilan almashtiriladi |

## Rasm

| Kalit | Oʻlcham | Joy |
|---|---|---|
| `cover_01` | 1920×1080 | Maqola muqovasi — halqa tashlash (qoziq qotirilgan, halqa harakatlanadi) |
| `bg_01` | 1920×720 | Hero ortidagi fon (odam yoʻq) |
| `sc_01_outro` | 1200×800 | Xulosa — doskada uzunligi turli 2 ta chiziq xolos |
| `cover_01_thumb` | 600×400 | Mundarija kichik rasmi |
| `cover_01_og` | 1200×630 | Ulashish oldindan koʻrinishi |

Uchala rasm 16-bit RPG piksel-artda ishlangan. Rasmlar `assets/img/` ichida WebP (jami taxminan 574 KB) holda saqlanadi va HTMLda nisbiy yoʻl bilan chaqiriladi — HTML va `assets/` papkasi birga koʻchirilishi kerak. Rasm yuklanmasa, oʻrniga tavsifli oʻrin koʻrinadi, sahifa ishlashiga taʼsir qilmaydi. Qahramon mimikasining 16 varianti personajlar paketidan olinib HTML ichiga joylashtirilgan (96px, taxminan 86 KB).

## Tekshiruv yozuvi

| Band | Natija |
|---|---|
| Konsol xatolari | 0 |
| Tashqi soʻrovlar | Shrift (IBM Plex Sans KR) bitta |
| Brauzer xotirasi | Foydalanilmaydi (0) |
| Maʼlumot bloklari | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` barchasi parsing oʻtdi · nuqta 56·bogʻlanish 66 · uzilgan bogʻlanish 0 · yakka nuqta 0 |
| ZIP toʻplam | Oʻtdi — 12 fayl, arxiv tekshiruvida xato yoʻq |
| Rasmlarni yuklash | Oʻtdi — 390 va 1280px da uchala rasm ham toʻgʻri koʻrinadi |
| 390px da gorizontal chiqib ketish | Oʻtdi — haqiqiy Chrome da `scrollWidth === 390`, chiqib ketgan element 0 ta (1280 va 768px da ham chiqish yoʻq) |
| Persona bahosi | Olti kishi oʻrtachasi **4.33** / 5.0 (tuzatishdan oldin 3.25 → 1-tur 3.92 → 2-tur 4.33) |

## Litsenziya

Hujjat va kod uchun muallifga murojaat qiling. **Personajlar (doktor, yordamchi Haru, drosophila tadqiqotchisi, AbaBot) nomi, sozlamasi va rasmlari muallif Ahn Sangsunga tegishli va ruxsatsiz ishlatilishi mumkin emas.**

Hisob sanasi 2026-11-20

---

<a id="ru"></a>

# Лаборатория статистики здоровья (health_stats_lab)

Серия исследовательских панелей объяснений, которая помогает читателю без специальной подготовки дочитать статистику здоровья до конца. Каждый выпуск — **один HTML-файл без внешних библиотек**, открывается двойным щелчком.

Текст · Ан Сансун ([о себе](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · генеральный директор M-Robo

## Язык

Эта серия доступна на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 языка или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом заходе на корейскую страницу, если язык браузера поддерживается, страница перейдёт на соответствующую языковую версию. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы открыть сразу на нужном языке, добавьте к адресу что-то вроде `?lang=en`.
- Имя языкового файла имеет вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Оглавление

| Номер | Название | Область | Файлы |
|---|---|---|---|
| 01 | Какими числами одобряют новый препарат — статистика клинических испытаний и ИИ | Статистика (основа) · искусственный интеллект (вспомогательно) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.ru.html) |

## Состав выпуска 01

Рассматриваем этапы от доклинических исследований до постмаркетингового наблюдения фазы 4 как произведение вероятностей, изучаем статистические правила, по которым решается прохождение и отсев, затем сами вычисляем среднее по малой выборке с неизвестной дисперсией. В конце добавляем ИИ и выясняем, на каких этапах он упрощает работу, а где ничего не меняется.

| Этап | Что разбираем | Модель, с которой можно работать |
|---|---|---|
| ① | Весь путь разработки лекарства и клинических испытаний | Модель прохождения барьеров — где отсеиваются кандидаты |
| ② | Статистическая проверка гипотез в клинике, планирование по числу событий | Модель решения — размер эффекта и размер выборки |
| ③ | Оценка среднего по малой выборке с неизвестной дисперсией (95% доверительный интервал по t-распределению) | Модель бросания колец — 100 оценок тем же методом |
| ④ | Ловушки подгрупп, базовый уровень, поиск без меток | Модель дартса · модель карты порядка · модель восстановления закрытого символа |
| ⑤ | Проверка с запечатанной предварительной информацией, анализ по этапам внедрения ИИ | Модель запечатанной оценки |

- Тема поединка: «Можно ли по начальной информации пандемии заранее указать вариант, уходящий от иммунитета» → итог **C (условно)**, вердикт отложен
- В конце страницы: ищущийся **указатель знаний** (56 точек, 66 связей) и **пакет онтологии и библиографии** (ZIP из 12 файлов)

## Правила чтения чисел

- Все числа модельных экспериментов на экране — **объяснительная модель с фиксированным seed**, а не реальные измерения. На каждом холсте стоит метка `Учебная модель · не реальные данные`.
- Снабжены сносками номера только числа, взятые из литературы; в таблице источников внизу есть ссылки на оригиналы.
- Пример шага ③ — «Antacids and plasma aluminum level» из главы о доверительных интервалах в Pagano и Gauvreau, *Principles of Biostatistics*, 2-е изд. (Duxbury, 2000); единица µg/L тоже из исходного примера.
- В списке 12 источников, из них только 1 вторичный — кейс-материал компании (в сноске так и указано). Остальное — научные статьи, официальные тексты учреждений и учебники.
- Материалы этого репозитория предназначены для обучения и не являются основанием для медицинских или инвестиционных решений.

## Файлы

| Файлы | Содержание |
|---|---|
| `01_clinical_stats_ai.html` | Текст выпуска 01 (один HTML, внешний запрос только для одного шрифта) |
| `IMG_01_clinical_stats_ai.md` | Спецификация иллюстраций — промпты трёх новых рисунков и порядок внедрения |
| `COVER_01_clinical_stats_ai.md` | Инструкция для обложки статьи (инструкция на корейском + промпт на английском + список проверки после получения) |
| `cover_manifest.json` | Обложка и сценические иллюстрации, положение в онтологии, состояние переводов |
| `docs/REVIEW_01_personas.md` | Результаты проверки шестью персонажами и журнал внесённых правок |
| `assets/img/` | Иллюстрации для обложки, фона и концовки, миниатюры и превью для публикации |
| `index.html` | Временная подсказка — переход к выпуску 01. Когда появится выпуск 2, страница оглавления заменит её |

## Рисунок

| Ключ | Размер | Место |
|---|---|---|
| `cover_01` | 1920×1080 | Обложка статьи — бросание колец (колышек неподвижен, кольцо двигается) |
| `bg_01` | 1920×720 | Фон за героем (без людей) |
| `sc_01_outro` | 1200×800 | Концовка — на доске только две палочки разной длины |
| `cover_01_thumb` | 600×400 | Миниатюра в оглавлении |
| `cover_01_og` | 1200×630 | Превью для публикации |

Все три рисунка выполнены в пиксель-арте 16-бит RPG. Рисунки лежат в `assets/img/` в формате WebP (всего около 574 KB), и HTML подгружает их по относительному пути — HTML и папку `assets/` нужно переносить вместе. Если рисунок не загрузился, вместо него появляется блок с описанием, на работу страницы это не влияет. 16 выражений персонажей взяты из набора персонажей и встроены в HTML (96px, около 86 KB).

## Журнал проверок

| Пункт | Результат |
|---|---|
| Ошибки консоли | 0 |
| Внешние запросы | Один шрифт (IBM Plex Sans KR) |
| Хранилище браузера | Не используется (0) |
| Блоки данных | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` все разбираются · 56 точек, 66 связей · разорванных связей 0 · изолированных точек 0 |
| ZIP пакета | Пройдено — 12 файлов, ошибок сжатия нет |
| Загрузка рисунков | Пройдено — все три рисунка отображаются корректно при 390 и 1280px |
| Горизонтальный выход за 390px | Пройдено — в реальном Chrome `scrollWidth === 390`, элементов за пределами 0 (при 1280 и 768px тоже без выхода) |
| Оценка персонажами | Среднее по шести персонажам **4.33** / 5.0 (до правок 3.25 → 1-я правка 3.92 → 2-я правка 4.33) |

## Лицензия

По документам и коду обращайтесь к автору. **Имена, описания и изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот) принадлежат автору Ан Сансуну и не могут использоваться без разрешения.**

Состояние на 2026-11-20

---

<a id="vi"></a>

# Phòng thí nghiệm Thống kê y tế (health_stats_lab)

Đây là loạt bảng điều khiển giải thích của phòng thí nghiệm nhằm giúp người không chuyên đọc hết thống kê y tế. Mỗi phần là **một tệp HTML đơn không cần thư viện ngoài**, nhấp đúp là mở được ngay.

Viết bởi Ahn Sangsun ([giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · Giám đốc điều hành M-Robo

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: dùng ô 🌐 chọn ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Mục lục

| Số | Tiêu đề | Lĩnh vực | Tệp |
|---|---|---|---|
| 01 | Thuốc mới được phê duyệt bằng những con số nào — thống kê thử nghiệm lâm sàng và AI | Thống kê học (chính) · Trí tuệ nhân tạo (hỗ trợ) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.vi.html) |

## Cấu trúc tập 01

Xem các cửa ải từ tiền lâm sàng đến pha 4 sau phê duyệt như một cấu trúc nhân, học các quy tắc phán định thống kê để đạt hay trượt, rồi tự tính trung bình của mẫu nhỏ khi chưa biết phương sai. Cuối cùng, khi đưa AI vào, ta xác định được chỗ nào trở nên đơn giản và chỗ nào vẫn giữ nguyên.

| Giai đoạn | Đối tượng | Mô hình có thể thao tác trực tiếp |
|---|---|---|
| ① | Toàn bộ quy trình phát triển thuốc và thử nghiệm lâm sàng | Mô hình qua cửa — ứng viên giảm ở đâu |
| ② | Kiểm định giả thuyết thống kê trong lâm sàng, thiết kế dựa trên số sự kiện | Mô hình phán định — kích thước hiệu quả và cỡ mẫu |
| ③ | Ước lượng trung bình mẫu nhỏ khi chưa biết phương sai (khoảng tin cậy 95% theo phân phối t) | Mô hình ném vòng — ước lượng 100 lần theo cùng một cách |
| ④ | Bẫy nhóm con, tỷ lệ nền, tìm kiếm không nhãn | Mô hình phi tiêu · mô hình bản đồ trình tự · mô hình khôi phục vị trí bị che |
| ⑤ | Kiểm chứng bịt kín thông tin trước, phân tích từng giai đoạn khi đưa AI vào | Mô hình chấm điểm niêm phong |

- Chủ đề đối đầu: “Có thể nhận diện trước biến thể né tránh chỉ từ thông tin giai đoạn đầu đại dịch không” → kết quả **C (có điều kiện)**, hoãn phán định
- Cuối trang có **chỉ mục tri thức** (56 điểm · 66 quan hệ) có thể tìm kiếm và **gói bản thể học · thư mục** (ZIP 12 tệp)

## Quy tắc đọc số liệu

- Mọi số liệu mô phỏng trên màn hình đều là **mô hình minh họa với seed cố định**, không phải giá trị đo thật. Mỗi canvas đều có nhãn `mô hình minh họa · không phải dữ liệu thật`.
- Chỉ những số lấy từ tài liệu mới có số chú thích, và bảng nguồn ở chân trang có liên kết nguyên văn.
- Ví dụ bước ③ là ví dụ “Antacids and plasma aluminum level” trong chương khoảng tin cậy của Pagano·Gauvreau, *Principles of Biostatistics* ấn bản 2 (Duxbury, 2000), và đơn vị µg/L cũng là đơn vị của ví dụ gốc.
- Tài liệu tham khảo gồm 12 mục, trong đó nguồn thứ cấp chỉ có 1 mục là tài liệu tình huống doanh nghiệp (đã ghi rõ trong chú thích). Phần còn lại là bài báo học thuật, bài công bố chính thức của tổ chức, và giáo trình.
- Tài liệu trong kho này chỉ phục vụ giáo dục và không phải căn cứ cho phán đoán y khoa hay đầu tư.

## Tệp

| Tệp | Nội dung |
|---|---|
| `01_clinical_stats_ai.html` | Tập 01 nội dung (HTML đơn, chỉ một yêu cầu bên ngoài là phông chữ) |
| `IMG_01_clinical_stats_ai.md` | Đặc tả sản xuất hình ảnh — prompt của 3 hình mới cần vẽ và quy trình áp dụng |
| `COVER_01_clinical_stats_ai.md` | Chỉ dẫn ảnh bìa bài (chỉ dẫn tiếng Hàn + prompt tiếng Anh + danh sách kiểm tra sau khi nhận) |
| `cover_manifest.json` | Hình bìa và cảnh, vị trí trong ontology, tình trạng ngôn ngữ bản dịch |
| `docs/REVIEW_01_personas.md` | Kết quả thẩm định của sáu persona và nhật ký áp dụng |
| `assets/img/` | Hình bìa, nền và outro cùng ảnh thu nhỏ và xem trước khi chia sẻ |
| `index.html` | Thông báo tạm — chuyển sang tập 01. Khi có tập 2 sẽ thay bằng trang mục lục |

## Hình

| Khóa | Kích thước | Vị trí |
|---|---|---|
| `cover_01` | 1920×1080 | Ảnh bìa bài — ném vòng (cọc cố định, vòng di chuyển) |
| `bg_01` | 1920×720 | Nền sau hero (không có nhân vật) |
| `sc_01_outro` | 1200×800 | Outro — trên bảng chỉ có hai thanh dài khác nhau |
| `cover_01_thumb` | 600×400 | Ảnh thu nhỏ mục lục |
| `cover_01_og` | 1200×630 | Xem trước khi chia sẻ |

Cả ba hình đều được làm theo phong cách pixel art RPG 16-bit. Hình được đặt ở `assets/img/` dạng WebP (tổng khoảng 574 KB) và HTML gọi bằng đường dẫn tương đối — phải chuyển cả HTML và thư mục `assets/` cùng nhau. Nếu không tải được hình, một khung thay thế có mô tả sẽ hiện ra nên chức năng trang không bị ảnh hưởng. 16 biểu cảm nhân vật được lấy từ bộ nhân vật và nhúng sẵn trong HTML (96px, khoảng 86 KB).

## Ghi chép kiểm tra

| Hạng mục | Kết quả |
|---|---|
| Lỗi console | 0 |
| Yêu cầu bên ngoài | Một phông chữ (IBM Plex Sans KR) |
| Kho lưu trữ trình duyệt | Dùng 0 |
| Khối dữ liệu | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` đều phân tích cú pháp thành công · 56 điểm·66 quan hệ · đứt quan hệ 0 · điểm cô lập 0 |
| Gói ZIP | Đạt — 12 tệp, kiểm tra nén không có lỗi |
| Tải hình | Đạt — cả ba hình hiển thị bình thường ở 390·1280px |
| Tràn ngang 390px | Đạt — trên Chrome thực tế `scrollWidth === 390`, 0 phần tử bị tràn (cũng không tràn ở 1280·768px) |
| Đánh giá persona | Trung bình sáu người **4.33** / 5.0 (trước khi áp dụng 3.25 → lần 1 3.92 → lần 2 4.33) |

## Giấy phép

Về tài liệu và mã nguồn, vui lòng liên hệ tác giả. **Tên, thiết lập và hình của nhân vật (Tiến sĩ·trợ lý Haru·Nhà nghiên cứu Ruồi giấm·AbaBot) thuộc về tác giả Ahn Sangsun và không được sử dụng khi chưa có sự cho phép.**

Thời điểm chuẩn 2026-11-20

---

<a id="zh"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 卫生统计研究室 (health_stats_lab)

这是一套研究室解读仪表板系列，让非专业读者也能读完卫生统计内容。每一篇都是**无需外部库的单一 HTML 文件**，双击即可打开。

撰文 · 安尚善（[简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)） · (株)M-Robo 代表

## 语言

本系列提供韩文原版及 6 种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次进入韩文页面时，若浏览器语言受支持，则会切换到对应语言版本。通过译文地址进入则直接打开。
- 在地址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## 目录

| 编号 | 标题 | 领域 | 文件 |
|---|---|---|---|
| 01 | 新药凭什么数字获批 — 临床试验的统计与 AI | 统计学（主）· 人工智能（辅） | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.zh.html) |

## 第 01 篇结构

从临床前到上市后 4 期的各道关卡，以乘法结构看待；学习区分通过与淘汰的统计判定规则；再直接计算事件数少的小样本的均值。最后引入 AI，分辨哪些环节因此变得简单、哪些环节依然保持原样。

| 步骤 | 内容 | 可操作的模型 |
|---|---|---|
| ① | 新药开发与临床试验的全流程 | 关卡通过模型 — 候选在哪里减少 |
| ② | 临床中的统计假设检验，基于事件数的设计 | 判定模型 — 效应量与样本量 |
| ③ | 小样本、方差未知时的均值估计（t 分布 95% 置信区间） | 套圈模型 — 用同一方法重复估计 100 次 |
| ④ | 亚组陷阱与基线率，无标签探索 | 飞镖模型 · 排序地图模型 · 遮字复原模型 |
| ⑤ | 事先信息封存验证，AI 引入各阶段分析 | 封存评分模型 |

- 对决主题：“仅凭疫情初期信息能否提前指认逃逸变异？” → 结果 **C（有条件）**，判定保留
- 页面末尾附有可搜索的**知识索引**（56 个点·66 个关系）以及**本体·文献包**（12 个文件的 ZIP）

## 如何读数字

- 画面中的模拟实验数值均为**固定随机种子的说明用模型**，并非实际测量值。每个画布上都标有 `说明用模型 · 非真实数据` 标记。
- 仅从文献引用的数值带有脚注编号，页脚来源表中提供原文链接。
- ③步示例取自 Pagano·Gauvreau, *Principles of Biostatistics*（第 2 版，Duxbury, 2000）置信区间章节的 “Antacids and plasma aluminum level” 例题，单位 µg/L 也是原例题的单位。
- 参考文献共 12 条，其中二手资料仅 1 条，即企业案例资料（正文脚注中已注明）。其余为学术期刊论文、机构官方文章及教材。
- 本仓库资料仅供教育用途，不作为医学判断或投资判断的依据。

## 文件

| 文件 | 内容 |
|---|---|
| `01_clinical_stats_ai.html` | 第 01 篇正文（单一 HTML，外部请求仅字体一个） |
| `IMG_01_clinical_stats_ai.md` | 图像制作说明书 — 待新绘 3 张图的提示词与采用流程 |
| `COVER_01_clinical_stats_ai.md` | 文章封面指令（韩文指令 + 英文提示词 + 收到后检查清单） |
| `cover_manifest.json` | 封面·场景图、本体位置、译文语言现状 |
| `docs/REVIEW_01_personas.md` | 六位人物角色的审阅结果与修改记录 |
| `assets/img/` | 封面·背景·结尾图及缩略图与分享预览 |
| `index.html` | 临时指引 — 前往第 01 篇。第 2 篇发布后将替换为目录页 |

## 图

| 键 | 尺寸 | 位置 |
|---|---|---|
| `cover_01` | 1920×1080 | 文章封面 — 套圈（桩子固定，圈会移动） |
| `bg_01` | 1920×720 | 首屏背景（无人物） |
| `sc_01_outro` | 1200×800 | 结尾 — 黑板上仅有两根长度不同的棍 |
| `cover_01_thumb` | 600×400 | 目录缩略图 |
| `cover_01_og` | 1200×630 | 分享预览 |

三张图均以 16 位 RPG 像素画制作。图片以 WebP 格式（合计约 574 KB）存于 `assets/img/`，HTML 通过相对路径调用——HTML 与 `assets/` 文件夹须一同搬移。若图片无法加载，会显示带说明的替代框，不影响页面功能。角色的 16 种表情取自角色包，已内嵌于 HTML 中（96px，约 86 KB）。

## 检查记录

| 项目 | 结果 |
|---|---|
| 控制台错误 | 0 |
| 外部请求 | 字体（IBM Plex Sans KR）一个 |
| 浏览器存储 | 使用 0 |
| 数据块 | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` 全部解析通过 · 点 56·关系 66 · 断开的关系 0 · 孤立点 0 |
| 包 ZIP | 通过 — 12 个文件，压缩检查无异常 |
| 图片加载 | 通过 — 390·1280px 下三张图均正常显示 |
| 390px 横向溢出 | 通过 — 在实际 Chrome 中 `scrollWidth === 390`，溢出元素 0 个（1280·768px 也无溢出） |
| 角色评审 | 六人平均 **4.33** / 5.0（修改前 3.25 → 第一轮 3.92 → 第二轮 4.33） |

## 许可协议

文档与代码请咨询作者。**角色（博士·助手 Haru·果蝇研究员·算盘宝）的名称、设定与图像归版权人安尚善所有，未经许可不得使用。**

截至 2026-11-20

---

<a id="en"></a>

# Health Statistics Lab (health_stats_lab)

This is a series of lab commentary dashboards that make health statistics readable to non-specialists from start to finish. Each installment is a **single HTML file with no external libraries**, and opens with a double-click.

Written by Ahn Sangsun ([About](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · CEO, M-Robo Inc.

## Language

This series is available in the original Korean and in six translations.

- To choose: pick from the 🌐 language selector at the top of the page, or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, you are moved to that language version. If you arrive via a translated URL, it opens as-is.
- Append `?lang=en` (or similar) to the URL to open directly in that language.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Contents

| No. | Title | Field | Files |
|---|---|---|---|
| 01 | Does a new drug get approved by which numbers? — Statistics and AI in clinical trials | Statistics (lead) · Artificial intelligence (support) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.en.html) |

## Installment 01 contents

From preclinical work through post-marketing Phase 4, we treat the hurdles as a multiplication structure, learn the statistical decision rules that separate pass from fail, then compute by hand the mean of a small sample with unknown variance. Finally, when AI is added, we identify which steps become simpler and which remain unchanged.

| Stage | What it covers | Interactive model |
|---|---|---|
| ① | The whole process of drug development and clinical trials | Gate-passing model — where do candidates get reduced? |
| ② | Statistical hypothesis testing in clinical settings; design based on the number of events | Decision model — effect size and sample size |
| ③ | Estimating the mean of a small sample with unknown variance (t-distribution 95% confidence interval) | Ring-toss model — estimating 100 times with the same method |
| ④ | Subgroup traps, base rates, exploration without labels | Dart model · ranking map model · masked-position reconstruction model |
| ⑤ | Sealed verification of prior information; step-by-step analysis of AI adoption | Sealed scoring model |

- Showdown topic: "Can one pick out evasive variants early using only information from the start of a pandemic?" → Result **C (conditional)**, verdict withheld
- At the end of the page: a searchable **knowledge index** (56 points, 66 relations) and an **ontology & bibliography package** (ZIP of 12 files)

## How to read the numbers

- All simulation figures on screen are **illustrative models with fixed seeds**, not actual measurements. Each canvas is labeled `Illustrative model · not real data`.
- Only figures taken from the literature carry footnote numbers, and the source table in the footer links to the originals.
- The step ③ example is the "Antacids and plasma aluminum level" example from the confidence-interval chapter of Pagano & Gauvreau, *Principles of Biostatistics* (2nd ed., Duxbury, 2000); the unit µg/L is also the original example's unit.
- There are 12 references; only one is secondary material — a corporate case study (noted as such in the footnotes). The rest are journal articles, official institutional publications, and textbooks.
- The materials in this repository are for education and are not a basis for medical or investment decisions.

## Files

| Files | Content |
|---|---|
| `01_clinical_stats_ai.html` | Installment 01 body (single HTML; one external request for a font) |
| `IMG_01_clinical_stats_ai.md` | Image production spec — prompts for the three new illustrations and the integration steps |
| `COVER_01_clinical_stats_ai.md` | Cover prompt for the article (Korean instructions + English prompt + checklist after receiving) |
| `cover_manifest.json` | Cover and scene illustrations, ontology placement, translation language status |
| `docs/REVIEW_01_personas.md` | Review results and change log from six personas |
| `assets/img/` | Illustrations for cover, background, and outro, plus thumbnail and share preview |
| `index.html` | Temporary notice — go to installment 01. When installment 2 exists, this will be replaced by a contents page |

## Figure

| Key | Size | Placement |
|---|---|---|
| `cover_01` | 1920×1080 | Article cover — ring toss (peg is fixed, ring moves) |
| `bg_01` | 1920×720 | Background behind hero (no figures) |
| `sc_01_outro` | 1200×800 | Outro — just two bars of different length on a chalkboard |
| `cover_01_thumb` | 600×400 | Contents thumbnail |
| `cover_01_og` | 1200×630 | Share preview |

All three images were made as 16-bit RPG pixel art. The pictures are placed as WebP in `assets/img/` (about 574 KB total) and referenced by relative path from the HTML — the HTML and the `assets/` folder must be moved together. If an image fails to load, a fallback box with a description appears in its place, so page functionality is unaffected. The 16 character expressions were extracted from the character pack and embedded in the HTML (96px, about 86 KB).

## Check log

| Item | Result |
|---|---|
| Console errors | 0 |
| External requests | One font (IBM Plex Sans KR) |
| Browser storage | Used: 0 |
| Data blocks | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` all parse successfully · 56 points · 66 relations · 0 broken relations · 0 isolated points |
| Package ZIP | Pass — 12 files, archive check clean |
| Image loading | Pass — all three images display correctly at 390 and 1280px |
| 390px horizontal overflow | Pass — in actual Chrome `scrollWidth === 390`, 0 overflowing elements (no overflow at 1280 or 768px either) |
| Persona review | Average of six people **4.33** / 5.0 (before changes 3.25 → 1st round 3.92 → 2nd round 4.33) |

## License

Please contact the author about the documents and code. **The names, settings, and illustrations of the characters (the Doctor, the assistant Haru, the Fruit Fly Researcher, and AbaBot) belong to the rights holder, Ahn Sangsun, and may not be used without permission.**

As of 2026-11-20

---

<a id="zh"></a>

# 卫生统计研究室 (health_stats_lab)

这是一套研究室解读仪表板系列，让非专业读者也能读完卫生统计内容。每一篇都是**无需外部库的单一 HTML 文件**，双击即可打开。

撰文 · 安尚善（[简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)） · (株)M-Robo 代表

## 语言

本系列提供韩文原版及 6 种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次进入韩文页面时，若浏览器语言受支持，则会切换到对应语言版本。通过译文地址进入则直接打开。
- 在地址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## 目录

| 编号 | 标题 | 领域 | 文件 |
|---|---|---|---|
| 01 | 新药凭什么数字获批 — 临床试验的统计与 AI | 统计学（主）· 人工智能（辅） | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.zh.html) |

## 第 01 篇结构

从临床前到上市后 4 期的各道关卡，以乘法结构看待；学习区分通过与淘汰的统计判定规则；再直接计算事件数少的小样本的均值。最后引入 AI，分辨哪些环节因此变得简单、哪些环节依然保持原样。

| 步骤 | 内容 | 可操作的模型 |
|---|---|---|
| ① | 新药开发与临床试验的全流程 | 关卡通过模型 — 候选在哪里减少 |
| ② | 临床中的统计假设检验，基于事件数的设计 | 判定模型 — 效应量与样本量 |
| ③ | 小样本、方差未知时的均值估计（t 分布 95% 置信区间） | 套圈模型 — 用同一方法重复估计 100 次 |
| ④ | 亚组陷阱与基线率，无标签探索 | 飞镖模型 · 排序地图模型 · 遮字复原模型 |
| ⑤ | 事先信息封存验证，AI 引入各阶段分析 | 封存评分模型 |

- 对决主题：“仅凭疫情初期信息能否提前指认逃逸变异？” → 结果 **C（有条件）**，判定保留
- 页面末尾附有可搜索的**知识索引**（56 个点·66 个关系）以及**本体·文献包**（12 个文件的 ZIP）

## 如何读数字

- 画面中的模拟实验数值均为**固定随机种子的说明用模型**，并非实际测量值。每个画布上都标有 `说明用模型 · 非真实数据` 标记。
- 仅从文献引用的数值带有脚注编号，页脚来源表中提供原文链接。
- ③步示例取自 Pagano·Gauvreau, *Principles of Biostatistics*（第 2 版，Duxbury, 2000）置信区间章节的 “Antacids and plasma aluminum level” 例题，单位 µg/L 也是原例题的单位。
- 参考文献共 12 条，其中二手资料仅 1 条，即企业案例资料（正文脚注中已注明）。其余为学术期刊论文、机构官方文章及教材。
- 本仓库资料仅供教育用途，不作为医学判断或投资判断的依据。

## 文件

| 文件 | 内容 |
|---|---|
| `01_clinical_stats_ai.html` | 第 01 篇正文（单一 HTML，外部请求仅字体一个） |
| `IMG_01_clinical_stats_ai.md` | 图像制作说明书 — 待新绘 3 张图的提示词与采用流程 |
| `COVER_01_clinical_stats_ai.md` | 文章封面指令（韩文指令 + 英文提示词 + 收到后检查清单） |
| `cover_manifest.json` | 封面·场景图、本体位置、译文语言现状 |
| `docs/REVIEW_01_personas.md` | 六位人物角色的审阅结果与修改记录 |
| `assets/img/` | 封面·背景·结尾图及缩略图与分享预览 |
| `index.html` | 临时指引 — 前往第 01 篇。第 2 篇发布后将替换为目录页 |

## 图

| 键 | 尺寸 | 位置 |
|---|---|---|
| `cover_01` | 1920×1080 | 文章封面 — 套圈（桩子固定，圈会移动） |
| `bg_01` | 1920×720 | 首屏背景（无人物） |
| `sc_01_outro` | 1200×800 | 结尾 — 黑板上仅有两根长度不同的棍 |
| `cover_01_thumb` | 600×400 | 目录缩略图 |
| `cover_01_og` | 1200×630 | 分享预览 |

三张图均以 16 位 RPG 像素画制作。图片以 WebP 格式（合计约 574 KB）存于 `assets/img/`，HTML 通过相对路径调用——HTML 与 `assets/` 文件夹须一同搬移。若图片无法加载，会显示带说明的替代框，不影响页面功能。角色的 16 种表情取自角色包，已内嵌于 HTML 中（96px，约 86 KB）。

## 检查记录

| 项目 | 结果 |
|---|---|
| 控制台错误 | 0 |
| 外部请求 | 字体（IBM Plex Sans KR）一个 |
| 浏览器存储 | 使用 0 |
| 数据块 | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` 全部解析通过 · 点 56·关系 66 · 断开的关系 0 · 孤立点 0 |
| 包 ZIP | 通过 — 12 个文件，压缩检查无异常 |
| 图片加载 | 通过 — 390·1280px 下三张图均正常显示 |
| 390px 横向溢出 | 通过 — 在实际 Chrome 中 `scrollWidth === 390`，溢出元素 0 个（1280·768px 也无溢出） |
| 角色评审 | 六人平均 **4.33** / 5.0（修改前 3.25 → 第一轮 3.92 → 第二轮 4.33） |

## 许可协议

文档与代码请咨询作者。**角色（博士·助手 Haru·果蝇研究员·算盘宝）的名称、设定与图像归版权人安尚善所有，未经许可不得使用。**

截至 2026-11-20

---

<a id="ja"></a>

# 保健統計研究室 (health_stats_lab)

保健統計を非専門の読者が最後まで読めるようにする研究室の解説ダッシュボードシリーズです。各編は**外部ライブラリのない単一HTMLファイル**で、ダブルクリックで直接開けます。

文 · アン・サンソン ([紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (株)M-Robo 代表

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## 目次

| 番号 | タイトル | 分野 | ファイル |
|---|---|---|---|
| 01 | 新薬はどんな数字で承認されるのか — 臨床試験の統計とAI | 統計学(主) · 人工知能(補助) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.ja.html) |

## 01編の構成

前臨床から承認後の第4相までの関門を掛け算の構造として見て、通過・脱落を分ける統計的判定規則を学び、分散の分からない小標本の平均を実際に計算してみます。最後にAIを入れると、どの部分が単純になり、どこがそのまま残るのかを見分けます。

| 段階 | 扱う内容 | 直接いじるモデル |
|---|---|---|
| ① | 新薬開発と臨床試験の全過程 | 関門通過モデル — 候補はどこで減るのか |
| ② | 臨床での統計的仮説検定、事例数に基づく設計 | 判定モデル — 効果サイズと標本数 |
| ③ | 分散の分からない小標本の平均推定 (t分布95%信頼区間) | 輪投げモデル — 同じ方法で100回推定 |
| ④ | 下位集団の罠・基礎比率、ラベルなしの探索 | ダーツモデル · 順序地図モデル · 隠された場所の復元モデル |
| ⑤ | 事前情報の封印検証、AI導入段階ごとの分析 | 封印採点モデル |

- 対決テーマ: 「パンデミック初期の情報だけで回避変異を先に指名できるか」→ 結果 **C(条件付き)**、判定保留
- ページ末尾に検索可能な**知識索引** (点56・関係66) と**オントロジー・書誌パッケージ** (12ファイルのZIP) を収録

## 数字を読む規則

- 画面のシミュレーション数値はすべて**シードを固定した説明用モデル**で、実際の測定値ではありません。キャンバスごとに `説明用モデル・実データではない` の表示が付いています。
- 文献から取った数値だけに脚注番号が付き、末尾の出典表に原文リンクがあります。
- ③段階の例はPagano・Gauvreau, *Principles of Biostatistics* 第2版(Duxbury, 2000)の信頼区間の章にある 'Antacids and plasma aluminum level' の例題で、単位µg/Lも原例題の単位です。
- 参考文献は12件で、二次資料は企業の事例資料1件だけです(脚注にそう書いています)。残りは学術誌の論文・機関の公式文書・教科書です。
- このリポジトリの資料は教育用で、医学的判断や投資判断の根拠ではありません。

## ファイル

| ファイル | 内容 |
|---|---|
| `01_clinical_stats_ai.html` | 01編本文 (単一HTML、外部リクエストはフォント1つ) |
| `IMG_01_clinical_stats_ai.md` | 画像制作仕様書 — 新たに描く絵3枚のプロンプトと反映手順 |
| `COVER_01_clinical_stats_ai.md` | 記事の表紙指示文 (韓国語の指示 + 英語プロンプト + 受け取った後の点検リスト) |
| `cover_manifest.json` | 表紙・場面の絵、オントロジーの位置、翻訳言語の状況 |
| `docs/REVIEW_01_personas.md` | ペルソナ6名の検収結果と反映記録 |
| `assets/img/` | 表紙・背景・アウトロの絵とサムネイル・共有プレビュー |
| `index.html` | 仮の案内 — 01編へ移動。2編ができたら目次ページに置き換えます |

## 図

| キー | サイズ | 位置 |
|---|---|---|
| `cover_01` | 1920×1080 | 記事の表紙 — 輪投げ(杭は固定、輪が動く) |
| `bg_01` | 1920×720 | ヒーローの後ろの背景 (人物なし) |
| `sc_01_outro` | 1200×800 | アウトロ — 黒板に長さの違う棒が2本あるだけ |
| `cover_01_thumb` | 600×400 | 目次のサムネイル |
| `cover_01_og` | 1200×630 | 共有プレビュー |

3枚とも16ビットRPGのドット絵で制作しました。絵は `assets/img/` にWebP(合計約574 KB)で置き、HTMLから相対パスで呼び出しています — HTMLと `assets/` フォルダは一緒に移動する必要があります。絵が読み込めない場合は説明入りの代替ボックスが代わりに表示されるので、ページの機能には影響しません。キャラクターの表情16種はキャラクターパックから抜き出し、HTMLに埋め込みました(96px、約86 KB)。

## 点検記録

| 項目 | 結果 |
|---|---|
| コンソールエラー | 0 |
| 外部リクエスト | フォント(IBM Plex Sans KR) 1つ |
| ブラウザ保存領域 | 使用 0 |
| データブロック | `kg-raw`・`kg-ld`・`refs-csl`・`page-meta` すべて解析OK · 点56・関係66 · 途切れた関係0 · 孤立点0 |
| パッケージZIP | 合格 — 12ファイル、圧縮検査に異常なし |
| 絵の読み込み | 合格 — 390・1280pxで3枚とも正常に表示 |
| 390pxで横あふれ | 合格 — 実際のChromeで `scrollWidth === 390`、あふれる要素0個 (1280・768pxでもあふれなし) |
| ペルソナ評価 | 6名の平均 **4.33** / 5.0 (反映前 3.25 → 1次 3.92 → 2次 4.33) |

## ライセンス

文書とコードは著者にお問い合わせください。**キャラクター(博士・助手ハル・ショウジョウバエ研究員・アバボット)の名前・設定・絵は著作権者のアン・サンソンに帰属し、許可なく使用できません。**

基準時点 2026-11-20

---

<a id="uz"></a>

# Sogʻliqni saqlash statistikasi laboratoriyasi (health_stats_lab)

Sogʻliqni saqlash statistikasini mutaxassis boʻlmagan oʻquvchi oxirigacha oʻqiy oladigan qilib yaratilgan tadqiqot laboratoriyasi sharhlar paneli seriyasi. Har bir qism **tashqi kutubxonasiz yagona HTML fayl** boʻlib, ikki marta bosish bilan ochiladi.

Muallif: Ahn Sangsun ([tanishtiruv](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · M-Robo kompaniyasi rahbari

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi variantda koʻriladi.

- Tanlash: sahifa tepasidagi menyudagi 🌐 til tanlagichida yoki pastki oʻng burchakdagi 🌐 bannerda tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganingizda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtadi. Tarjima manziliga kirsangiz, shu holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Til fayli `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Mundarija

| Raqam | Sarlavha | Soha | Fayllar |
|---|---|---|---|
| 01 | Yangi dori qanday raqamlar bilan ruxsat oladi — klinik sinovlarning statistikasi va sun'iy intellekt | Statistika (asosiy) · sun'iy intellekt (yordamchi) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.uz.html) |

## 01-qism tarkibi

Preklinikadan 4-bosqich klinik kuzatuvgacha boʻlgan toʻsiqlarni koʻpaytirish tuzilmasi sifatida koʻrib chiqamiz, oʻtish va rad etishni ajratadigan statistik qaror qoidasini oʻrganamiz, keyin dispersiyasi nomaʼlum kichik namuna oʻrtachasini oʻzimiz hisoblaymiz. Oxirida sun'iy intellekt qoʻshilganda qaysi bosqich soddalashadi va qaysi biri oʻzgarmay qolishini ajratamiz.

| Bosqich | Nima qilamiz | Qoʻlda sinaladigan model |
|---|---|---|
| ① | Dori ishlab chiqish va klinik sinovlarning butun jarayoni | Toʻsiqdan oʻtish modeli — nomzodlar qayerda kamayadi |
| ② | Klinikada statistik gipoteza sinovi, voqealar soniga asoslangan loyiha | Qaror modeli — effekt kattaligi va namuna soni |
| ③ | Dispersiyasi nomaʼlum kichik namunada oʻrtacha bahosi (t taqsimot, 95% ishonch oraligʻi) | Halqa tashlash modeli — xuddi shu usul bilan 100 marta baholash |
| ④ | Kichik guruh tuzogʻi va asos foizi, belgisiz qidiruv | Nishon modeli · tartib xaritasi modeli · niqoblangan harfni tiklash modeli |
| ⑤ | Oldindan maʼlumotni muhrlangan tekshirish, sun'iy intellekt joriy etish bosqichlarini tahlil qilish | Muhrlangan baholash modeli |

- Bellashuv mavzusi: “Pandemiyaning dastlabki maʼlumoti bilan qochuvchi mutatsiyani oldindan nomlash mumkinmi” → natija **C (shartli)**, hukm kechiktirildi
- Sahifa oxirida qidiriladigan **bilimlar indeksi** (56 nuqta, 66 bogʻlanish) va **ontologiya va bibliografiya toʻplami** (12 fayldan iborat ZIP) mavjud

## Raqamlarni oʻqish qoidasi

- Ekrandagi simulyatsiya raqamlari barchasi **tasodifiy urugʻi qotirilgan tushuntirish modellari** boʻlib, haqiqiy oʻlchov natijalari emas. Har bir kanvada `Tushuntirish modeli · haqiqiy maʼlumot emas` belgisi bor.
- Faqat adabiyotdan olingan raqamlarga izoh raqami qoʻyilgan, pastki manbalar jadvalida asl havolalar bor.
- ③-bosqich misoli Pagano·Gauvreau, *Principles of Biostatistics* 2-nashri (Duxbury, 2000) ishonch oraligʻi bobidagi ‘Antacids and plasma aluminum level’ namunasi, µg/L birligi ham asl namunadagidek.
- Adabiyotlar roʻyxati 12 ta, ikkilamchi manba faqat 1 ta kompaniya keys maʼlumoti (izohda shunday yozilgan). Qolganlari ilmiy jurnal maqolalari, tashkilotlarning rasmiy matnlari va darsliklar.
- Bu omborning maʼlumotlari taʼlim uchun boʻlib, tibbiy yoki investitsion qarorlar uchun asos emas.

## Fayllar

| Fayllar | Mazmun |
|---|---|
| `01_clinical_stats_ai.html` | 01-qism asosiy matni (yagona HTML, tashqi soʻrov — bitta shrift) |
| `IMG_01_clinical_stats_ai.md` | Rasm ishlab chiqarish spetsifikatsiyasi — yangi chiziladigan 3 rasm uchun prompt va joriy etish tartibi |
| `COVER_01_clinical_stats_ai.md` | Maqola muqovasi koʻrsatmasi (koreyscha koʻrsatma + inglizcha prompt + olingandan keyingi tekshiruv roʻyxati) |
| `cover_manifest.json` | Muqova va sahna rasmlari, ontologiyadagi oʻrni, tarjima tillari holati |
| `docs/REVIEW_01_personas.md` | Olti persona tekshiruvi natijalari va joriy etish yozuvi |
| `assets/img/` | Muqova, fon va xulosa rasmlari hamda kichik rasm va ulashish oldindan koʻrinishi |
| `index.html` | Vaqtinchalik xabar — 01-qismga oʻting. 2-qism chiqqanda mundarija sahifasi bilan almashtiriladi |

## Rasm

| Kalit | Oʻlcham | Joy |
|---|---|---|
| `cover_01` | 1920×1080 | Maqola muqovasi — halqa tashlash (qoziq qotirilgan, halqa harakatlanadi) |
| `bg_01` | 1920×720 | Hero ortidagi fon (odam yoʻq) |
| `sc_01_outro` | 1200×800 | Xulosa — doskada uzunligi turli 2 ta chiziq xolos |
| `cover_01_thumb` | 600×400 | Mundarija kichik rasmi |
| `cover_01_og` | 1200×630 | Ulashish oldindan koʻrinishi |

Uchala rasm 16-bit RPG piksel-artda ishlangan. Rasmlar `assets/img/` ichida WebP (jami taxminan 574 KB) holda saqlanadi va HTMLda nisbiy yoʻl bilan chaqiriladi — HTML va `assets/` papkasi birga koʻchirilishi kerak. Rasm yuklanmasa, oʻrniga tavsifli oʻrin koʻrinadi, sahifa ishlashiga taʼsir qilmaydi. Qahramon mimikasining 16 varianti personajlar paketidan olinib HTML ichiga joylashtirilgan (96px, taxminan 86 KB).

## Tekshiruv yozuvi

| Band | Natija |
|---|---|
| Konsol xatolari | 0 |
| Tashqi soʻrovlar | Shrift (IBM Plex Sans KR) bitta |
| Brauzer xotirasi | Foydalanilmaydi (0) |
| Maʼlumot bloklari | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` barchasi parsing oʻtdi · nuqta 56·bogʻlanish 66 · uzilgan bogʻlanish 0 · yakka nuqta 0 |
| ZIP toʻplam | Oʻtdi — 12 fayl, arxiv tekshiruvida xato yoʻq |
| Rasmlarni yuklash | Oʻtdi — 390 va 1280px da uchala rasm ham toʻgʻri koʻrinadi |
| 390px da gorizontal chiqib ketish | Oʻtdi — haqiqiy Chrome da `scrollWidth === 390`, chiqib ketgan element 0 ta (1280 va 768px da ham chiqish yoʻq) |
| Persona bahosi | Olti kishi oʻrtachasi **4.33** / 5.0 (tuzatishdan oldin 3.25 → 1-tur 3.92 → 2-tur 4.33) |

## Litsenziya

Hujjat va kod uchun muallifga murojaat qiling. **Personajlar (doktor, yordamchi Haru, drosophila tadqiqotchisi, AbaBot) nomi, sozlamasi va rasmlari muallif Ahn Sangsunga tegishli va ruxsatsiz ishlatilishi mumkin emas.**

Hisob sanasi 2026-11-20

---

<a id="ru"></a>

# Лаборатория статистики здоровья (health_stats_lab)

Серия исследовательских панелей объяснений, которая помогает читателю без специальной подготовки дочитать статистику здоровья до конца. Каждый выпуск — **один HTML-файл без внешних библиотек**, открывается двойным щелчком.

Текст · Ан Сансун ([о себе](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · генеральный директор M-Robo

## Язык

Эта серия доступна на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 языка или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом заходе на корейскую страницу, если язык браузера поддерживается, страница перейдёт на соответствующую языковую версию. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы открыть сразу на нужном языке, добавьте к адресу что-то вроде `?lang=en`.
- Имя языкового файла имеет вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Оглавление

| Номер | Название | Область | Файлы |
|---|---|---|---|
| 01 | Какими числами одобряют новый препарат — статистика клинических испытаний и ИИ | Статистика (основа) · искусственный интеллект (вспомогательно) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.ru.html) |

## Состав выпуска 01

Рассматриваем этапы от доклинических исследований до постмаркетингового наблюдения фазы 4 как произведение вероятностей, изучаем статистические правила, по которым решается прохождение и отсев, затем сами вычисляем среднее по малой выборке с неизвестной дисперсией. В конце добавляем ИИ и выясняем, на каких этапах он упрощает работу, а где ничего не меняется.

| Этап | Что разбираем | Модель, с которой можно работать |
|---|---|---|
| ① | Весь путь разработки лекарства и клинических испытаний | Модель прохождения барьеров — где отсеиваются кандидаты |
| ② | Статистическая проверка гипотез в клинике, планирование по числу событий | Модель решения — размер эффекта и размер выборки |
| ③ | Оценка среднего по малой выборке с неизвестной дисперсией (95% доверительный интервал по t-распределению) | Модель бросания колец — 100 оценок тем же методом |
| ④ | Ловушки подгрупп, базовый уровень, поиск без меток | Модель дартса · модель карты порядка · модель восстановления закрытого символа |
| ⑤ | Проверка с запечатанной предварительной информацией, анализ по этапам внедрения ИИ | Модель запечатанной оценки |

- Тема поединка: «Можно ли по начальной информации пандемии заранее указать вариант, уходящий от иммунитета» → итог **C (условно)**, вердикт отложен
- В конце страницы: ищущийся **указатель знаний** (56 точек, 66 связей) и **пакет онтологии и библиографии** (ZIP из 12 файлов)

## Правила чтения чисел

- Все числа модельных экспериментов на экране — **объяснительная модель с фиксированным seed**, а не реальные измерения. На каждом холсте стоит метка `Учебная модель · не реальные данные`.
- Снабжены сносками номера только числа, взятые из литературы; в таблице источников внизу есть ссылки на оригиналы.
- Пример шага ③ — «Antacids and plasma aluminum level» из главы о доверительных интервалах в Pagano и Gauvreau, *Principles of Biostatistics*, 2-е изд. (Duxbury, 2000); единица µg/L тоже из исходного примера.
- В списке 12 источников, из них только 1 вторичный — кейс-материал компании (в сноске так и указано). Остальное — научные статьи, официальные тексты учреждений и учебники.
- Материалы этого репозитория предназначены для обучения и не являются основанием для медицинских или инвестиционных решений.

## Файлы

| Файлы | Содержание |
|---|---|
| `01_clinical_stats_ai.html` | Текст выпуска 01 (один HTML, внешний запрос только для одного шрифта) |
| `IMG_01_clinical_stats_ai.md` | Спецификация иллюстраций — промпты трёх новых рисунков и порядок внедрения |
| `COVER_01_clinical_stats_ai.md` | Инструкция для обложки статьи (инструкция на корейском + промпт на английском + список проверки после получения) |
| `cover_manifest.json` | Обложка и сценические иллюстрации, положение в онтологии, состояние переводов |
| `docs/REVIEW_01_personas.md` | Результаты проверки шестью персонажами и журнал внесённых правок |
| `assets/img/` | Иллюстрации для обложки, фона и концовки, миниатюры и превью для публикации |
| `index.html` | Временная подсказка — переход к выпуску 01. Когда появится выпуск 2, страница оглавления заменит её |

## Рисунок

| Ключ | Размер | Место |
|---|---|---|
| `cover_01` | 1920×1080 | Обложка статьи — бросание колец (колышек неподвижен, кольцо двигается) |
| `bg_01` | 1920×720 | Фон за героем (без людей) |
| `sc_01_outro` | 1200×800 | Концовка — на доске только две палочки разной длины |
| `cover_01_thumb` | 600×400 | Миниатюра в оглавлении |
| `cover_01_og` | 1200×630 | Превью для публикации |

Все три рисунка выполнены в пиксель-арте 16-бит RPG. Рисунки лежат в `assets/img/` в формате WebP (всего около 574 KB), и HTML подгружает их по относительному пути — HTML и папку `assets/` нужно переносить вместе. Если рисунок не загрузился, вместо него появляется блок с описанием, на работу страницы это не влияет. 16 выражений персонажей взяты из набора персонажей и встроены в HTML (96px, около 86 KB).

## Журнал проверок

| Пункт | Результат |
|---|---|
| Ошибки консоли | 0 |
| Внешние запросы | Один шрифт (IBM Plex Sans KR) |
| Хранилище браузера | Не используется (0) |
| Блоки данных | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` все разбираются · 56 точек, 66 связей · разорванных связей 0 · изолированных точек 0 |
| ZIP пакета | Пройдено — 12 файлов, ошибок сжатия нет |
| Загрузка рисунков | Пройдено — все три рисунка отображаются корректно при 390 и 1280px |
| Горизонтальный выход за 390px | Пройдено — в реальном Chrome `scrollWidth === 390`, элементов за пределами 0 (при 1280 и 768px тоже без выхода) |
| Оценка персонажами | Среднее по шести персонажам **4.33** / 5.0 (до правок 3.25 → 1-я правка 3.92 → 2-я правка 4.33) |

## Лицензия

По документам и коду обращайтесь к автору. **Имена, описания и изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот) принадлежат автору Ан Сансуну и не могут использоваться без разрешения.**

Состояние на 2026-11-20

---

<a id="vi"></a>

# Phòng thí nghiệm Thống kê y tế (health_stats_lab)

Đây là loạt bảng điều khiển giải thích của phòng thí nghiệm nhằm giúp người không chuyên đọc hết thống kê y tế. Mỗi phần là **một tệp HTML đơn không cần thư viện ngoài**, nhấp đúp là mở được ngay.

Viết bởi Ahn Sangsun ([giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · Giám đốc điều hành M-Robo

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: dùng ô 🌐 chọn ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Mục lục

| Số | Tiêu đề | Lĩnh vực | Tệp |
|---|---|---|---|
| 01 | Thuốc mới được phê duyệt bằng những con số nào — thống kê thử nghiệm lâm sàng và AI | Thống kê học (chính) · Trí tuệ nhân tạo (hỗ trợ) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.vi.html) |

## Cấu trúc tập 01

Xem các cửa ải từ tiền lâm sàng đến pha 4 sau phê duyệt như một cấu trúc nhân, học các quy tắc phán định thống kê để đạt hay trượt, rồi tự tính trung bình của mẫu nhỏ khi chưa biết phương sai. Cuối cùng, khi đưa AI vào, ta xác định được chỗ nào trở nên đơn giản và chỗ nào vẫn giữ nguyên.

| Giai đoạn | Đối tượng | Mô hình có thể thao tác trực tiếp |
|---|---|---|
| ① | Toàn bộ quy trình phát triển thuốc và thử nghiệm lâm sàng | Mô hình qua cửa — ứng viên giảm ở đâu |
| ② | Kiểm định giả thuyết thống kê trong lâm sàng, thiết kế dựa trên số sự kiện | Mô hình phán định — kích thước hiệu quả và cỡ mẫu |
| ③ | Ước lượng trung bình mẫu nhỏ khi chưa biết phương sai (khoảng tin cậy 95% theo phân phối t) | Mô hình ném vòng — ước lượng 100 lần theo cùng một cách |
| ④ | Bẫy nhóm con, tỷ lệ nền, tìm kiếm không nhãn | Mô hình phi tiêu · mô hình bản đồ trình tự · mô hình khôi phục vị trí bị che |
| ⑤ | Kiểm chứng bịt kín thông tin trước, phân tích từng giai đoạn khi đưa AI vào | Mô hình chấm điểm niêm phong |

- Chủ đề đối đầu: “Có thể nhận diện trước biến thể né tránh chỉ từ thông tin giai đoạn đầu đại dịch không” → kết quả **C (có điều kiện)**, hoãn phán định
- Cuối trang có **chỉ mục tri thức** (56 điểm · 66 quan hệ) có thể tìm kiếm và **gói bản thể học · thư mục** (ZIP 12 tệp)

## Quy tắc đọc số liệu

- Mọi số liệu mô phỏng trên màn hình đều là **mô hình minh họa với seed cố định**, không phải giá trị đo thật. Mỗi canvas đều có nhãn `mô hình minh họa · không phải dữ liệu thật`.
- Chỉ những số lấy từ tài liệu mới có số chú thích, và bảng nguồn ở chân trang có liên kết nguyên văn.
- Ví dụ bước ③ là ví dụ “Antacids and plasma aluminum level” trong chương khoảng tin cậy của Pagano·Gauvreau, *Principles of Biostatistics* ấn bản 2 (Duxbury, 2000), và đơn vị µg/L cũng là đơn vị của ví dụ gốc.
- Tài liệu tham khảo gồm 12 mục, trong đó nguồn thứ cấp chỉ có 1 mục là tài liệu tình huống doanh nghiệp (đã ghi rõ trong chú thích). Phần còn lại là bài báo học thuật, bài công bố chính thức của tổ chức, và giáo trình.
- Tài liệu trong kho này chỉ phục vụ giáo dục và không phải căn cứ cho phán đoán y khoa hay đầu tư.

## Tệp

| Tệp | Nội dung |
|---|---|
| `01_clinical_stats_ai.html` | Tập 01 nội dung (HTML đơn, chỉ một yêu cầu bên ngoài là phông chữ) |
| `IMG_01_clinical_stats_ai.md` | Đặc tả sản xuất hình ảnh — prompt của 3 hình mới cần vẽ và quy trình áp dụng |
| `COVER_01_clinical_stats_ai.md` | Chỉ dẫn ảnh bìa bài (chỉ dẫn tiếng Hàn + prompt tiếng Anh + danh sách kiểm tra sau khi nhận) |
| `cover_manifest.json` | Hình bìa và cảnh, vị trí trong ontology, tình trạng ngôn ngữ bản dịch |
| `docs/REVIEW_01_personas.md` | Kết quả thẩm định của sáu persona và nhật ký áp dụng |
| `assets/img/` | Hình bìa, nền và outro cùng ảnh thu nhỏ và xem trước khi chia sẻ |
| `index.html` | Thông báo tạm — chuyển sang tập 01. Khi có tập 2 sẽ thay bằng trang mục lục |

## Hình

| Khóa | Kích thước | Vị trí |
|---|---|---|
| `cover_01` | 1920×1080 | Ảnh bìa bài — ném vòng (cọc cố định, vòng di chuyển) |
| `bg_01` | 1920×720 | Nền sau hero (không có nhân vật) |
| `sc_01_outro` | 1200×800 | Outro — trên bảng chỉ có hai thanh dài khác nhau |
| `cover_01_thumb` | 600×400 | Ảnh thu nhỏ mục lục |
| `cover_01_og` | 1200×630 | Xem trước khi chia sẻ |

Cả ba hình đều được làm theo phong cách pixel art RPG 16-bit. Hình được đặt ở `assets/img/` dạng WebP (tổng khoảng 574 KB) và HTML gọi bằng đường dẫn tương đối — phải chuyển cả HTML và thư mục `assets/` cùng nhau. Nếu không tải được hình, một khung thay thế có mô tả sẽ hiện ra nên chức năng trang không bị ảnh hưởng. 16 biểu cảm nhân vật được lấy từ bộ nhân vật và nhúng sẵn trong HTML (96px, khoảng 86 KB).

## Ghi chép kiểm tra

| Hạng mục | Kết quả |
|---|---|
| Lỗi console | 0 |
| Yêu cầu bên ngoài | Một phông chữ (IBM Plex Sans KR) |
| Kho lưu trữ trình duyệt | Dùng 0 |
| Khối dữ liệu | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` đều phân tích cú pháp thành công · 56 điểm·66 quan hệ · đứt quan hệ 0 · điểm cô lập 0 |
| Gói ZIP | Đạt — 12 tệp, kiểm tra nén không có lỗi |
| Tải hình | Đạt — cả ba hình hiển thị bình thường ở 390·1280px |
| Tràn ngang 390px | Đạt — trên Chrome thực tế `scrollWidth === 390`, 0 phần tử bị tràn (cũng không tràn ở 1280·768px) |
| Đánh giá persona | Trung bình sáu người **4.33** / 5.0 (trước khi áp dụng 3.25 → lần 1 3.92 → lần 2 4.33) |

## Giấy phép

Về tài liệu và mã nguồn, vui lòng liên hệ tác giả. **Tên, thiết lập và hình của nhân vật (Tiến sĩ·trợ lý Haru·Nhà nghiên cứu Ruồi giấm·AbaBot) thuộc về tác giả Ahn Sangsun và không được sử dụng khi chưa có sự cho phép.**

Thời điểm chuẩn 2026-11-20

---

<a id="ja"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 保健統計研究室 (health_stats_lab)

保健統計を非専門の読者が最後まで読めるようにする研究室の解説ダッシュボードシリーズです。各編は**外部ライブラリのない単一HTMLファイル**で、ダブルクリックで直接開けます。

文 · アン・サンソン ([紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (株)M-Robo 代表

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## 目次

| 番号 | タイトル | 分野 | ファイル |
|---|---|---|---|
| 01 | 新薬はどんな数字で承認されるのか — 臨床試験の統計とAI | 統計学(主) · 人工知能(補助) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.ja.html) |

## 01編の構成

前臨床から承認後の第4相までの関門を掛け算の構造として見て、通過・脱落を分ける統計的判定規則を学び、分散の分からない小標本の平均を実際に計算してみます。最後にAIを入れると、どの部分が単純になり、どこがそのまま残るのかを見分けます。

| 段階 | 扱う内容 | 直接いじるモデル |
|---|---|---|
| ① | 新薬開発と臨床試験の全過程 | 関門通過モデル — 候補はどこで減るのか |
| ② | 臨床での統計的仮説検定、事例数に基づく設計 | 判定モデル — 効果サイズと標本数 |
| ③ | 分散の分からない小標本の平均推定 (t分布95%信頼区間) | 輪投げモデル — 同じ方法で100回推定 |
| ④ | 下位集団の罠・基礎比率、ラベルなしの探索 | ダーツモデル · 順序地図モデル · 隠された場所の復元モデル |
| ⑤ | 事前情報の封印検証、AI導入段階ごとの分析 | 封印採点モデル |

- 対決テーマ: 「パンデミック初期の情報だけで回避変異を先に指名できるか」→ 結果 **C(条件付き)**、判定保留
- ページ末尾に検索可能な**知識索引** (点56・関係66) と**オントロジー・書誌パッケージ** (12ファイルのZIP) を収録

## 数字を読む規則

- 画面のシミュレーション数値はすべて**シードを固定した説明用モデル**で、実際の測定値ではありません。キャンバスごとに `説明用モデル・実データではない` の表示が付いています。
- 文献から取った数値だけに脚注番号が付き、末尾の出典表に原文リンクがあります。
- ③段階の例はPagano・Gauvreau, *Principles of Biostatistics* 第2版(Duxbury, 2000)の信頼区間の章にある 'Antacids and plasma aluminum level' の例題で、単位µg/Lも原例題の単位です。
- 参考文献は12件で、二次資料は企業の事例資料1件だけです(脚注にそう書いています)。残りは学術誌の論文・機関の公式文書・教科書です。
- このリポジトリの資料は教育用で、医学的判断や投資判断の根拠ではありません。

## ファイル

| ファイル | 内容 |
|---|---|
| `01_clinical_stats_ai.html` | 01編本文 (単一HTML、外部リクエストはフォント1つ) |
| `IMG_01_clinical_stats_ai.md` | 画像制作仕様書 — 新たに描く絵3枚のプロンプトと反映手順 |
| `COVER_01_clinical_stats_ai.md` | 記事の表紙指示文 (韓国語の指示 + 英語プロンプト + 受け取った後の点検リスト) |
| `cover_manifest.json` | 表紙・場面の絵、オントロジーの位置、翻訳言語の状況 |
| `docs/REVIEW_01_personas.md` | ペルソナ6名の検収結果と反映記録 |
| `assets/img/` | 表紙・背景・アウトロの絵とサムネイル・共有プレビュー |
| `index.html` | 仮の案内 — 01編へ移動。2編ができたら目次ページに置き換えます |

## 図

| キー | サイズ | 位置 |
|---|---|---|
| `cover_01` | 1920×1080 | 記事の表紙 — 輪投げ(杭は固定、輪が動く) |
| `bg_01` | 1920×720 | ヒーローの後ろの背景 (人物なし) |
| `sc_01_outro` | 1200×800 | アウトロ — 黒板に長さの違う棒が2本あるだけ |
| `cover_01_thumb` | 600×400 | 目次のサムネイル |
| `cover_01_og` | 1200×630 | 共有プレビュー |

3枚とも16ビットRPGのドット絵で制作しました。絵は `assets/img/` にWebP(合計約574 KB)で置き、HTMLから相対パスで呼び出しています — HTMLと `assets/` フォルダは一緒に移動する必要があります。絵が読み込めない場合は説明入りの代替ボックスが代わりに表示されるので、ページの機能には影響しません。キャラクターの表情16種はキャラクターパックから抜き出し、HTMLに埋め込みました(96px、約86 KB)。

## 点検記録

| 項目 | 結果 |
|---|---|
| コンソールエラー | 0 |
| 外部リクエスト | フォント(IBM Plex Sans KR) 1つ |
| ブラウザ保存領域 | 使用 0 |
| データブロック | `kg-raw`・`kg-ld`・`refs-csl`・`page-meta` すべて解析OK · 点56・関係66 · 途切れた関係0 · 孤立点0 |
| パッケージZIP | 合格 — 12ファイル、圧縮検査に異常なし |
| 絵の読み込み | 合格 — 390・1280pxで3枚とも正常に表示 |
| 390pxで横あふれ | 合格 — 実際のChromeで `scrollWidth === 390`、あふれる要素0個 (1280・768pxでもあふれなし) |
| ペルソナ評価 | 6名の平均 **4.33** / 5.0 (反映前 3.25 → 1次 3.92 → 2次 4.33) |

## ライセンス

文書とコードは著者にお問い合わせください。**キャラクター(博士・助手ハル・ショウジョウバエ研究員・アバボット)の名前・設定・絵は著作権者のアン・サンソンに帰属し、許可なく使用できません。**

基準時点 2026-11-20

---

<a id="en"></a>

# Health Statistics Lab (health_stats_lab)

This is a series of lab commentary dashboards that make health statistics readable to non-specialists from start to finish. Each installment is a **single HTML file with no external libraries**, and opens with a double-click.

Written by Ahn Sangsun ([About](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · CEO, M-Robo Inc.

## Language

This series is available in the original Korean and in six translations.

- To choose: pick from the 🌐 language selector at the top of the page, or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, you are moved to that language version. If you arrive via a translated URL, it opens as-is.
- Append `?lang=en` (or similar) to the URL to open directly in that language.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Contents

| No. | Title | Field | Files |
|---|---|---|---|
| 01 | Does a new drug get approved by which numbers? — Statistics and AI in clinical trials | Statistics (lead) · Artificial intelligence (support) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.en.html) |

## Installment 01 contents

From preclinical work through post-marketing Phase 4, we treat the hurdles as a multiplication structure, learn the statistical decision rules that separate pass from fail, then compute by hand the mean of a small sample with unknown variance. Finally, when AI is added, we identify which steps become simpler and which remain unchanged.

| Stage | What it covers | Interactive model |
|---|---|---|
| ① | The whole process of drug development and clinical trials | Gate-passing model — where do candidates get reduced? |
| ② | Statistical hypothesis testing in clinical settings; design based on the number of events | Decision model — effect size and sample size |
| ③ | Estimating the mean of a small sample with unknown variance (t-distribution 95% confidence interval) | Ring-toss model — estimating 100 times with the same method |
| ④ | Subgroup traps, base rates, exploration without labels | Dart model · ranking map model · masked-position reconstruction model |
| ⑤ | Sealed verification of prior information; step-by-step analysis of AI adoption | Sealed scoring model |

- Showdown topic: "Can one pick out evasive variants early using only information from the start of a pandemic?" → Result **C (conditional)**, verdict withheld
- At the end of the page: a searchable **knowledge index** (56 points, 66 relations) and an **ontology & bibliography package** (ZIP of 12 files)

## How to read the numbers

- All simulation figures on screen are **illustrative models with fixed seeds**, not actual measurements. Each canvas is labeled `Illustrative model · not real data`.
- Only figures taken from the literature carry footnote numbers, and the source table in the footer links to the originals.
- The step ③ example is the "Antacids and plasma aluminum level" example from the confidence-interval chapter of Pagano & Gauvreau, *Principles of Biostatistics* (2nd ed., Duxbury, 2000); the unit µg/L is also the original example's unit.
- There are 12 references; only one is secondary material — a corporate case study (noted as such in the footnotes). The rest are journal articles, official institutional publications, and textbooks.
- The materials in this repository are for education and are not a basis for medical or investment decisions.

## Files

| Files | Content |
|---|---|
| `01_clinical_stats_ai.html` | Installment 01 body (single HTML; one external request for a font) |
| `IMG_01_clinical_stats_ai.md` | Image production spec — prompts for the three new illustrations and the integration steps |
| `COVER_01_clinical_stats_ai.md` | Cover prompt for the article (Korean instructions + English prompt + checklist after receiving) |
| `cover_manifest.json` | Cover and scene illustrations, ontology placement, translation language status |
| `docs/REVIEW_01_personas.md` | Review results and change log from six personas |
| `assets/img/` | Illustrations for cover, background, and outro, plus thumbnail and share preview |
| `index.html` | Temporary notice — go to installment 01. When installment 2 exists, this will be replaced by a contents page |

## Figure

| Key | Size | Placement |
|---|---|---|
| `cover_01` | 1920×1080 | Article cover — ring toss (peg is fixed, ring moves) |
| `bg_01` | 1920×720 | Background behind hero (no figures) |
| `sc_01_outro` | 1200×800 | Outro — just two bars of different length on a chalkboard |
| `cover_01_thumb` | 600×400 | Contents thumbnail |
| `cover_01_og` | 1200×630 | Share preview |

All three images were made as 16-bit RPG pixel art. The pictures are placed as WebP in `assets/img/` (about 574 KB total) and referenced by relative path from the HTML — the HTML and the `assets/` folder must be moved together. If an image fails to load, a fallback box with a description appears in its place, so page functionality is unaffected. The 16 character expressions were extracted from the character pack and embedded in the HTML (96px, about 86 KB).

## Check log

| Item | Result |
|---|---|
| Console errors | 0 |
| External requests | One font (IBM Plex Sans KR) |
| Browser storage | Used: 0 |
| Data blocks | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` all parse successfully · 56 points · 66 relations · 0 broken relations · 0 isolated points |
| Package ZIP | Pass — 12 files, archive check clean |
| Image loading | Pass — all three images display correctly at 390 and 1280px |
| 390px horizontal overflow | Pass — in actual Chrome `scrollWidth === 390`, 0 overflowing elements (no overflow at 1280 or 768px either) |
| Persona review | Average of six people **4.33** / 5.0 (before changes 3.25 → 1st round 3.92 → 2nd round 4.33) |

## License

Please contact the author about the documents and code. **The names, settings, and illustrations of the characters (the Doctor, the assistant Haru, the Fruit Fly Researcher, and AbaBot) belong to the rights holder, Ahn Sangsun, and may not be used without permission.**

As of 2026-11-20

---

<a id="zh"></a>

# 卫生统计研究室 (health_stats_lab)

这是一套研究室解读仪表板系列，让非专业读者也能读完卫生统计内容。每一篇都是**无需外部库的单一 HTML 文件**，双击即可打开。

撰文 · 安尚善（[简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)） · (株)M-Robo 代表

## 语言

本系列提供韩文原版及 6 种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次进入韩文页面时，若浏览器语言受支持，则会切换到对应语言版本。通过译文地址进入则直接打开。
- 在地址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## 目录

| 编号 | 标题 | 领域 | 文件 |
|---|---|---|---|
| 01 | 新药凭什么数字获批 — 临床试验的统计与 AI | 统计学（主）· 人工智能（辅） | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.zh.html) |

## 第 01 篇结构

从临床前到上市后 4 期的各道关卡，以乘法结构看待；学习区分通过与淘汰的统计判定规则；再直接计算事件数少的小样本的均值。最后引入 AI，分辨哪些环节因此变得简单、哪些环节依然保持原样。

| 步骤 | 内容 | 可操作的模型 |
|---|---|---|
| ① | 新药开发与临床试验的全流程 | 关卡通过模型 — 候选在哪里减少 |
| ② | 临床中的统计假设检验，基于事件数的设计 | 判定模型 — 效应量与样本量 |
| ③ | 小样本、方差未知时的均值估计（t 分布 95% 置信区间） | 套圈模型 — 用同一方法重复估计 100 次 |
| ④ | 亚组陷阱与基线率，无标签探索 | 飞镖模型 · 排序地图模型 · 遮字复原模型 |
| ⑤ | 事先信息封存验证，AI 引入各阶段分析 | 封存评分模型 |

- 对决主题：“仅凭疫情初期信息能否提前指认逃逸变异？” → 结果 **C（有条件）**，判定保留
- 页面末尾附有可搜索的**知识索引**（56 个点·66 个关系）以及**本体·文献包**（12 个文件的 ZIP）

## 如何读数字

- 画面中的模拟实验数值均为**固定随机种子的说明用模型**，并非实际测量值。每个画布上都标有 `说明用模型 · 非真实数据` 标记。
- 仅从文献引用的数值带有脚注编号，页脚来源表中提供原文链接。
- ③步示例取自 Pagano·Gauvreau, *Principles of Biostatistics*（第 2 版，Duxbury, 2000）置信区间章节的 “Antacids and plasma aluminum level” 例题，单位 µg/L 也是原例题的单位。
- 参考文献共 12 条，其中二手资料仅 1 条，即企业案例资料（正文脚注中已注明）。其余为学术期刊论文、机构官方文章及教材。
- 本仓库资料仅供教育用途，不作为医学判断或投资判断的依据。

## 文件

| 文件 | 内容 |
|---|---|
| `01_clinical_stats_ai.html` | 第 01 篇正文（单一 HTML，外部请求仅字体一个） |
| `IMG_01_clinical_stats_ai.md` | 图像制作说明书 — 待新绘 3 张图的提示词与采用流程 |
| `COVER_01_clinical_stats_ai.md` | 文章封面指令（韩文指令 + 英文提示词 + 收到后检查清单） |
| `cover_manifest.json` | 封面·场景图、本体位置、译文语言现状 |
| `docs/REVIEW_01_personas.md` | 六位人物角色的审阅结果与修改记录 |
| `assets/img/` | 封面·背景·结尾图及缩略图与分享预览 |
| `index.html` | 临时指引 — 前往第 01 篇。第 2 篇发布后将替换为目录页 |

## 图

| 键 | 尺寸 | 位置 |
|---|---|---|
| `cover_01` | 1920×1080 | 文章封面 — 套圈（桩子固定，圈会移动） |
| `bg_01` | 1920×720 | 首屏背景（无人物） |
| `sc_01_outro` | 1200×800 | 结尾 — 黑板上仅有两根长度不同的棍 |
| `cover_01_thumb` | 600×400 | 目录缩略图 |
| `cover_01_og` | 1200×630 | 分享预览 |

三张图均以 16 位 RPG 像素画制作。图片以 WebP 格式（合计约 574 KB）存于 `assets/img/`，HTML 通过相对路径调用——HTML 与 `assets/` 文件夹须一同搬移。若图片无法加载，会显示带说明的替代框，不影响页面功能。角色的 16 种表情取自角色包，已内嵌于 HTML 中（96px，约 86 KB）。

## 检查记录

| 项目 | 结果 |
|---|---|
| 控制台错误 | 0 |
| 外部请求 | 字体（IBM Plex Sans KR）一个 |
| 浏览器存储 | 使用 0 |
| 数据块 | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` 全部解析通过 · 点 56·关系 66 · 断开的关系 0 · 孤立点 0 |
| 包 ZIP | 通过 — 12 个文件，压缩检查无异常 |
| 图片加载 | 通过 — 390·1280px 下三张图均正常显示 |
| 390px 横向溢出 | 通过 — 在实际 Chrome 中 `scrollWidth === 390`，溢出元素 0 个（1280·768px 也无溢出） |
| 角色评审 | 六人平均 **4.33** / 5.0（修改前 3.25 → 第一轮 3.92 → 第二轮 4.33） |

## 许可协议

文档与代码请咨询作者。**角色（博士·助手 Haru·果蝇研究员·算盘宝）的名称、设定与图像归版权人安尚善所有，未经许可不得使用。**

截至 2026-11-20

---

<a id="ja"></a>

# 保健統計研究室 (health_stats_lab)

保健統計を非専門の読者が最後まで読めるようにする研究室の解説ダッシュボードシリーズです。各編は**外部ライブラリのない単一HTMLファイル**で、ダブルクリックで直接開けます。

文 · アン・サンソン ([紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (株)M-Robo 代表

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## 目次

| 番号 | タイトル | 分野 | ファイル |
|---|---|---|---|
| 01 | 新薬はどんな数字で承認されるのか — 臨床試験の統計とAI | 統計学(主) · 人工知能(補助) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.ja.html) |

## 01編の構成

前臨床から承認後の第4相までの関門を掛け算の構造として見て、通過・脱落を分ける統計的判定規則を学び、分散の分からない小標本の平均を実際に計算してみます。最後にAIを入れると、どの部分が単純になり、どこがそのまま残るのかを見分けます。

| 段階 | 扱う内容 | 直接いじるモデル |
|---|---|---|
| ① | 新薬開発と臨床試験の全過程 | 関門通過モデル — 候補はどこで減るのか |
| ② | 臨床での統計的仮説検定、事例数に基づく設計 | 判定モデル — 効果サイズと標本数 |
| ③ | 分散の分からない小標本の平均推定 (t分布95%信頼区間) | 輪投げモデル — 同じ方法で100回推定 |
| ④ | 下位集団の罠・基礎比率、ラベルなしの探索 | ダーツモデル · 順序地図モデル · 隠された場所の復元モデル |
| ⑤ | 事前情報の封印検証、AI導入段階ごとの分析 | 封印採点モデル |

- 対決テーマ: 「パンデミック初期の情報だけで回避変異を先に指名できるか」→ 結果 **C(条件付き)**、判定保留
- ページ末尾に検索可能な**知識索引** (点56・関係66) と**オントロジー・書誌パッケージ** (12ファイルのZIP) を収録

## 数字を読む規則

- 画面のシミュレーション数値はすべて**シードを固定した説明用モデル**で、実際の測定値ではありません。キャンバスごとに `説明用モデル・実データではない` の表示が付いています。
- 文献から取った数値だけに脚注番号が付き、末尾の出典表に原文リンクがあります。
- ③段階の例はPagano・Gauvreau, *Principles of Biostatistics* 第2版(Duxbury, 2000)の信頼区間の章にある 'Antacids and plasma aluminum level' の例題で、単位µg/Lも原例題の単位です。
- 参考文献は12件で、二次資料は企業の事例資料1件だけです(脚注にそう書いています)。残りは学術誌の論文・機関の公式文書・教科書です。
- このリポジトリの資料は教育用で、医学的判断や投資判断の根拠ではありません。

## ファイル

| ファイル | 内容 |
|---|---|
| `01_clinical_stats_ai.html` | 01編本文 (単一HTML、外部リクエストはフォント1つ) |
| `IMG_01_clinical_stats_ai.md` | 画像制作仕様書 — 新たに描く絵3枚のプロンプトと反映手順 |
| `COVER_01_clinical_stats_ai.md` | 記事の表紙指示文 (韓国語の指示 + 英語プロンプト + 受け取った後の点検リスト) |
| `cover_manifest.json` | 表紙・場面の絵、オントロジーの位置、翻訳言語の状況 |
| `docs/REVIEW_01_personas.md` | ペルソナ6名の検収結果と反映記録 |
| `assets/img/` | 表紙・背景・アウトロの絵とサムネイル・共有プレビュー |
| `index.html` | 仮の案内 — 01編へ移動。2編ができたら目次ページに置き換えます |

## 図

| キー | サイズ | 位置 |
|---|---|---|
| `cover_01` | 1920×1080 | 記事の表紙 — 輪投げ(杭は固定、輪が動く) |
| `bg_01` | 1920×720 | ヒーローの後ろの背景 (人物なし) |
| `sc_01_outro` | 1200×800 | アウトロ — 黒板に長さの違う棒が2本あるだけ |
| `cover_01_thumb` | 600×400 | 目次のサムネイル |
| `cover_01_og` | 1200×630 | 共有プレビュー |

3枚とも16ビットRPGのドット絵で制作しました。絵は `assets/img/` にWebP(合計約574 KB)で置き、HTMLから相対パスで呼び出しています — HTMLと `assets/` フォルダは一緒に移動する必要があります。絵が読み込めない場合は説明入りの代替ボックスが代わりに表示されるので、ページの機能には影響しません。キャラクターの表情16種はキャラクターパックから抜き出し、HTMLに埋め込みました(96px、約86 KB)。

## 点検記録

| 項目 | 結果 |
|---|---|
| コンソールエラー | 0 |
| 外部リクエスト | フォント(IBM Plex Sans KR) 1つ |
| ブラウザ保存領域 | 使用 0 |
| データブロック | `kg-raw`・`kg-ld`・`refs-csl`・`page-meta` すべて解析OK · 点56・関係66 · 途切れた関係0 · 孤立点0 |
| パッケージZIP | 合格 — 12ファイル、圧縮検査に異常なし |
| 絵の読み込み | 合格 — 390・1280pxで3枚とも正常に表示 |
| 390pxで横あふれ | 合格 — 実際のChromeで `scrollWidth === 390`、あふれる要素0個 (1280・768pxでもあふれなし) |
| ペルソナ評価 | 6名の平均 **4.33** / 5.0 (反映前 3.25 → 1次 3.92 → 2次 4.33) |

## ライセンス

文書とコードは著者にお問い合わせください。**キャラクター(博士・助手ハル・ショウジョウバエ研究員・アバボット)の名前・設定・絵は著作権者のアン・サンソンに帰属し、許可なく使用できません。**

基準時点 2026-11-20

---

<a id="uz"></a>

# Sogʻliqni saqlash statistikasi laboratoriyasi (health_stats_lab)

Sogʻliqni saqlash statistikasini mutaxassis boʻlmagan oʻquvchi oxirigacha oʻqiy oladigan qilib yaratilgan tadqiqot laboratoriyasi sharhlar paneli seriyasi. Har bir qism **tashqi kutubxonasiz yagona HTML fayl** boʻlib, ikki marta bosish bilan ochiladi.

Muallif: Ahn Sangsun ([tanishtiruv](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · M-Robo kompaniyasi rahbari

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi variantda koʻriladi.

- Tanlash: sahifa tepasidagi menyudagi 🌐 til tanlagichida yoki pastki oʻng burchakdagi 🌐 bannerda tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganingizda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtadi. Tarjima manziliga kirsangiz, shu holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Til fayli `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Mundarija

| Raqam | Sarlavha | Soha | Fayllar |
|---|---|---|---|
| 01 | Yangi dori qanday raqamlar bilan ruxsat oladi — klinik sinovlarning statistikasi va sun'iy intellekt | Statistika (asosiy) · sun'iy intellekt (yordamchi) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.uz.html) |

## 01-qism tarkibi

Preklinikadan 4-bosqich klinik kuzatuvgacha boʻlgan toʻsiqlarni koʻpaytirish tuzilmasi sifatida koʻrib chiqamiz, oʻtish va rad etishni ajratadigan statistik qaror qoidasini oʻrganamiz, keyin dispersiyasi nomaʼlum kichik namuna oʻrtachasini oʻzimiz hisoblaymiz. Oxirida sun'iy intellekt qoʻshilganda qaysi bosqich soddalashadi va qaysi biri oʻzgarmay qolishini ajratamiz.

| Bosqich | Nima qilamiz | Qoʻlda sinaladigan model |
|---|---|---|
| ① | Dori ishlab chiqish va klinik sinovlarning butun jarayoni | Toʻsiqdan oʻtish modeli — nomzodlar qayerda kamayadi |
| ② | Klinikada statistik gipoteza sinovi, voqealar soniga asoslangan loyiha | Qaror modeli — effekt kattaligi va namuna soni |
| ③ | Dispersiyasi nomaʼlum kichik namunada oʻrtacha bahosi (t taqsimot, 95% ishonch oraligʻi) | Halqa tashlash modeli — xuddi shu usul bilan 100 marta baholash |
| ④ | Kichik guruh tuzogʻi va asos foizi, belgisiz qidiruv | Nishon modeli · tartib xaritasi modeli · niqoblangan harfni tiklash modeli |
| ⑤ | Oldindan maʼlumotni muhrlangan tekshirish, sun'iy intellekt joriy etish bosqichlarini tahlil qilish | Muhrlangan baholash modeli |

- Bellashuv mavzusi: “Pandemiyaning dastlabki maʼlumoti bilan qochuvchi mutatsiyani oldindan nomlash mumkinmi” → natija **C (shartli)**, hukm kechiktirildi
- Sahifa oxirida qidiriladigan **bilimlar indeksi** (56 nuqta, 66 bogʻlanish) va **ontologiya va bibliografiya toʻplami** (12 fayldan iborat ZIP) mavjud

## Raqamlarni oʻqish qoidasi

- Ekrandagi simulyatsiya raqamlari barchasi **tasodifiy urugʻi qotirilgan tushuntirish modellari** boʻlib, haqiqiy oʻlchov natijalari emas. Har bir kanvada `Tushuntirish modeli · haqiqiy maʼlumot emas` belgisi bor.
- Faqat adabiyotdan olingan raqamlarga izoh raqami qoʻyilgan, pastki manbalar jadvalida asl havolalar bor.
- ③-bosqich misoli Pagano·Gauvreau, *Principles of Biostatistics* 2-nashri (Duxbury, 2000) ishonch oraligʻi bobidagi ‘Antacids and plasma aluminum level’ namunasi, µg/L birligi ham asl namunadagidek.
- Adabiyotlar roʻyxati 12 ta, ikkilamchi manba faqat 1 ta kompaniya keys maʼlumoti (izohda shunday yozilgan). Qolganlari ilmiy jurnal maqolalari, tashkilotlarning rasmiy matnlari va darsliklar.
- Bu omborning maʼlumotlari taʼlim uchun boʻlib, tibbiy yoki investitsion qarorlar uchun asos emas.

## Fayllar

| Fayllar | Mazmun |
|---|---|
| `01_clinical_stats_ai.html` | 01-qism asosiy matni (yagona HTML, tashqi soʻrov — bitta shrift) |
| `IMG_01_clinical_stats_ai.md` | Rasm ishlab chiqarish spetsifikatsiyasi — yangi chiziladigan 3 rasm uchun prompt va joriy etish tartibi |
| `COVER_01_clinical_stats_ai.md` | Maqola muqovasi koʻrsatmasi (koreyscha koʻrsatma + inglizcha prompt + olingandan keyingi tekshiruv roʻyxati) |
| `cover_manifest.json` | Muqova va sahna rasmlari, ontologiyadagi oʻrni, tarjima tillari holati |
| `docs/REVIEW_01_personas.md` | Olti persona tekshiruvi natijalari va joriy etish yozuvi |
| `assets/img/` | Muqova, fon va xulosa rasmlari hamda kichik rasm va ulashish oldindan koʻrinishi |
| `index.html` | Vaqtinchalik xabar — 01-qismga oʻting. 2-qism chiqqanda mundarija sahifasi bilan almashtiriladi |

## Rasm

| Kalit | Oʻlcham | Joy |
|---|---|---|
| `cover_01` | 1920×1080 | Maqola muqovasi — halqa tashlash (qoziq qotirilgan, halqa harakatlanadi) |
| `bg_01` | 1920×720 | Hero ortidagi fon (odam yoʻq) |
| `sc_01_outro` | 1200×800 | Xulosa — doskada uzunligi turli 2 ta chiziq xolos |
| `cover_01_thumb` | 600×400 | Mundarija kichik rasmi |
| `cover_01_og` | 1200×630 | Ulashish oldindan koʻrinishi |

Uchala rasm 16-bit RPG piksel-artda ishlangan. Rasmlar `assets/img/` ichida WebP (jami taxminan 574 KB) holda saqlanadi va HTMLda nisbiy yoʻl bilan chaqiriladi — HTML va `assets/` papkasi birga koʻchirilishi kerak. Rasm yuklanmasa, oʻrniga tavsifli oʻrin koʻrinadi, sahifa ishlashiga taʼsir qilmaydi. Qahramon mimikasining 16 varianti personajlar paketidan olinib HTML ichiga joylashtirilgan (96px, taxminan 86 KB).

## Tekshiruv yozuvi

| Band | Natija |
|---|---|
| Konsol xatolari | 0 |
| Tashqi soʻrovlar | Shrift (IBM Plex Sans KR) bitta |
| Brauzer xotirasi | Foydalanilmaydi (0) |
| Maʼlumot bloklari | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` barchasi parsing oʻtdi · nuqta 56·bogʻlanish 66 · uzilgan bogʻlanish 0 · yakka nuqta 0 |
| ZIP toʻplam | Oʻtdi — 12 fayl, arxiv tekshiruvida xato yoʻq |
| Rasmlarni yuklash | Oʻtdi — 390 va 1280px da uchala rasm ham toʻgʻri koʻrinadi |
| 390px da gorizontal chiqib ketish | Oʻtdi — haqiqiy Chrome da `scrollWidth === 390`, chiqib ketgan element 0 ta (1280 va 768px da ham chiqish yoʻq) |
| Persona bahosi | Olti kishi oʻrtachasi **4.33** / 5.0 (tuzatishdan oldin 3.25 → 1-tur 3.92 → 2-tur 4.33) |

## Litsenziya

Hujjat va kod uchun muallifga murojaat qiling. **Personajlar (doktor, yordamchi Haru, drosophila tadqiqotchisi, AbaBot) nomi, sozlamasi va rasmlari muallif Ahn Sangsunga tegishli va ruxsatsiz ishlatilishi mumkin emas.**

Hisob sanasi 2026-11-20

---

<a id="ru"></a>

# Лаборатория статистики здоровья (health_stats_lab)

Серия исследовательских панелей объяснений, которая помогает читателю без специальной подготовки дочитать статистику здоровья до конца. Каждый выпуск — **один HTML-файл без внешних библиотек**, открывается двойным щелчком.

Текст · Ан Сансун ([о себе](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · генеральный директор M-Robo

## Язык

Эта серия доступна на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 языка или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом заходе на корейскую страницу, если язык браузера поддерживается, страница перейдёт на соответствующую языковую версию. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы открыть сразу на нужном языке, добавьте к адресу что-то вроде `?lang=en`.
- Имя языкового файла имеет вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Оглавление

| Номер | Название | Область | Файлы |
|---|---|---|---|
| 01 | Какими числами одобряют новый препарат — статистика клинических испытаний и ИИ | Статистика (основа) · искусственный интеллект (вспомогательно) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.ru.html) |

## Состав выпуска 01

Рассматриваем этапы от доклинических исследований до постмаркетингового наблюдения фазы 4 как произведение вероятностей, изучаем статистические правила, по которым решается прохождение и отсев, затем сами вычисляем среднее по малой выборке с неизвестной дисперсией. В конце добавляем ИИ и выясняем, на каких этапах он упрощает работу, а где ничего не меняется.

| Этап | Что разбираем | Модель, с которой можно работать |
|---|---|---|
| ① | Весь путь разработки лекарства и клинических испытаний | Модель прохождения барьеров — где отсеиваются кандидаты |
| ② | Статистическая проверка гипотез в клинике, планирование по числу событий | Модель решения — размер эффекта и размер выборки |
| ③ | Оценка среднего по малой выборке с неизвестной дисперсией (95% доверительный интервал по t-распределению) | Модель бросания колец — 100 оценок тем же методом |
| ④ | Ловушки подгрупп, базовый уровень, поиск без меток | Модель дартса · модель карты порядка · модель восстановления закрытого символа |
| ⑤ | Проверка с запечатанной предварительной информацией, анализ по этапам внедрения ИИ | Модель запечатанной оценки |

- Тема поединка: «Можно ли по начальной информации пандемии заранее указать вариант, уходящий от иммунитета» → итог **C (условно)**, вердикт отложен
- В конце страницы: ищущийся **указатель знаний** (56 точек, 66 связей) и **пакет онтологии и библиографии** (ZIP из 12 файлов)

## Правила чтения чисел

- Все числа модельных экспериментов на экране — **объяснительная модель с фиксированным seed**, а не реальные измерения. На каждом холсте стоит метка `Учебная модель · не реальные данные`.
- Снабжены сносками номера только числа, взятые из литературы; в таблице источников внизу есть ссылки на оригиналы.
- Пример шага ③ — «Antacids and plasma aluminum level» из главы о доверительных интервалах в Pagano и Gauvreau, *Principles of Biostatistics*, 2-е изд. (Duxbury, 2000); единица µg/L тоже из исходного примера.
- В списке 12 источников, из них только 1 вторичный — кейс-материал компании (в сноске так и указано). Остальное — научные статьи, официальные тексты учреждений и учебники.
- Материалы этого репозитория предназначены для обучения и не являются основанием для медицинских или инвестиционных решений.

## Файлы

| Файлы | Содержание |
|---|---|
| `01_clinical_stats_ai.html` | Текст выпуска 01 (один HTML, внешний запрос только для одного шрифта) |
| `IMG_01_clinical_stats_ai.md` | Спецификация иллюстраций — промпты трёх новых рисунков и порядок внедрения |
| `COVER_01_clinical_stats_ai.md` | Инструкция для обложки статьи (инструкция на корейском + промпт на английском + список проверки после получения) |
| `cover_manifest.json` | Обложка и сценические иллюстрации, положение в онтологии, состояние переводов |
| `docs/REVIEW_01_personas.md` | Результаты проверки шестью персонажами и журнал внесённых правок |
| `assets/img/` | Иллюстрации для обложки, фона и концовки, миниатюры и превью для публикации |
| `index.html` | Временная подсказка — переход к выпуску 01. Когда появится выпуск 2, страница оглавления заменит её |

## Рисунок

| Ключ | Размер | Место |
|---|---|---|
| `cover_01` | 1920×1080 | Обложка статьи — бросание колец (колышек неподвижен, кольцо двигается) |
| `bg_01` | 1920×720 | Фон за героем (без людей) |
| `sc_01_outro` | 1200×800 | Концовка — на доске только две палочки разной длины |
| `cover_01_thumb` | 600×400 | Миниатюра в оглавлении |
| `cover_01_og` | 1200×630 | Превью для публикации |

Все три рисунка выполнены в пиксель-арте 16-бит RPG. Рисунки лежат в `assets/img/` в формате WebP (всего около 574 KB), и HTML подгружает их по относительному пути — HTML и папку `assets/` нужно переносить вместе. Если рисунок не загрузился, вместо него появляется блок с описанием, на работу страницы это не влияет. 16 выражений персонажей взяты из набора персонажей и встроены в HTML (96px, около 86 KB).

## Журнал проверок

| Пункт | Результат |
|---|---|
| Ошибки консоли | 0 |
| Внешние запросы | Один шрифт (IBM Plex Sans KR) |
| Хранилище браузера | Не используется (0) |
| Блоки данных | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` все разбираются · 56 точек, 66 связей · разорванных связей 0 · изолированных точек 0 |
| ZIP пакета | Пройдено — 12 файлов, ошибок сжатия нет |
| Загрузка рисунков | Пройдено — все три рисунка отображаются корректно при 390 и 1280px |
| Горизонтальный выход за 390px | Пройдено — в реальном Chrome `scrollWidth === 390`, элементов за пределами 0 (при 1280 и 768px тоже без выхода) |
| Оценка персонажами | Среднее по шести персонажам **4.33** / 5.0 (до правок 3.25 → 1-я правка 3.92 → 2-я правка 4.33) |

## Лицензия

По документам и коду обращайтесь к автору. **Имена, описания и изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот) принадлежат автору Ан Сансуну и не могут использоваться без разрешения.**

Состояние на 2026-11-20

---

<a id="vi"></a>

# Phòng thí nghiệm Thống kê y tế (health_stats_lab)

Đây là loạt bảng điều khiển giải thích của phòng thí nghiệm nhằm giúp người không chuyên đọc hết thống kê y tế. Mỗi phần là **một tệp HTML đơn không cần thư viện ngoài**, nhấp đúp là mở được ngay.

Viết bởi Ahn Sangsun ([giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · Giám đốc điều hành M-Robo

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: dùng ô 🌐 chọn ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Mục lục

| Số | Tiêu đề | Lĩnh vực | Tệp |
|---|---|---|---|
| 01 | Thuốc mới được phê duyệt bằng những con số nào — thống kê thử nghiệm lâm sàng và AI | Thống kê học (chính) · Trí tuệ nhân tạo (hỗ trợ) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.vi.html) |

## Cấu trúc tập 01

Xem các cửa ải từ tiền lâm sàng đến pha 4 sau phê duyệt như một cấu trúc nhân, học các quy tắc phán định thống kê để đạt hay trượt, rồi tự tính trung bình của mẫu nhỏ khi chưa biết phương sai. Cuối cùng, khi đưa AI vào, ta xác định được chỗ nào trở nên đơn giản và chỗ nào vẫn giữ nguyên.

| Giai đoạn | Đối tượng | Mô hình có thể thao tác trực tiếp |
|---|---|---|
| ① | Toàn bộ quy trình phát triển thuốc và thử nghiệm lâm sàng | Mô hình qua cửa — ứng viên giảm ở đâu |
| ② | Kiểm định giả thuyết thống kê trong lâm sàng, thiết kế dựa trên số sự kiện | Mô hình phán định — kích thước hiệu quả và cỡ mẫu |
| ③ | Ước lượng trung bình mẫu nhỏ khi chưa biết phương sai (khoảng tin cậy 95% theo phân phối t) | Mô hình ném vòng — ước lượng 100 lần theo cùng một cách |
| ④ | Bẫy nhóm con, tỷ lệ nền, tìm kiếm không nhãn | Mô hình phi tiêu · mô hình bản đồ trình tự · mô hình khôi phục vị trí bị che |
| ⑤ | Kiểm chứng bịt kín thông tin trước, phân tích từng giai đoạn khi đưa AI vào | Mô hình chấm điểm niêm phong |

- Chủ đề đối đầu: “Có thể nhận diện trước biến thể né tránh chỉ từ thông tin giai đoạn đầu đại dịch không” → kết quả **C (có điều kiện)**, hoãn phán định
- Cuối trang có **chỉ mục tri thức** (56 điểm · 66 quan hệ) có thể tìm kiếm và **gói bản thể học · thư mục** (ZIP 12 tệp)

## Quy tắc đọc số liệu

- Mọi số liệu mô phỏng trên màn hình đều là **mô hình minh họa với seed cố định**, không phải giá trị đo thật. Mỗi canvas đều có nhãn `mô hình minh họa · không phải dữ liệu thật`.
- Chỉ những số lấy từ tài liệu mới có số chú thích, và bảng nguồn ở chân trang có liên kết nguyên văn.
- Ví dụ bước ③ là ví dụ “Antacids and plasma aluminum level” trong chương khoảng tin cậy của Pagano·Gauvreau, *Principles of Biostatistics* ấn bản 2 (Duxbury, 2000), và đơn vị µg/L cũng là đơn vị của ví dụ gốc.
- Tài liệu tham khảo gồm 12 mục, trong đó nguồn thứ cấp chỉ có 1 mục là tài liệu tình huống doanh nghiệp (đã ghi rõ trong chú thích). Phần còn lại là bài báo học thuật, bài công bố chính thức của tổ chức, và giáo trình.
- Tài liệu trong kho này chỉ phục vụ giáo dục và không phải căn cứ cho phán đoán y khoa hay đầu tư.

## Tệp

| Tệp | Nội dung |
|---|---|
| `01_clinical_stats_ai.html` | Tập 01 nội dung (HTML đơn, chỉ một yêu cầu bên ngoài là phông chữ) |
| `IMG_01_clinical_stats_ai.md` | Đặc tả sản xuất hình ảnh — prompt của 3 hình mới cần vẽ và quy trình áp dụng |
| `COVER_01_clinical_stats_ai.md` | Chỉ dẫn ảnh bìa bài (chỉ dẫn tiếng Hàn + prompt tiếng Anh + danh sách kiểm tra sau khi nhận) |
| `cover_manifest.json` | Hình bìa và cảnh, vị trí trong ontology, tình trạng ngôn ngữ bản dịch |
| `docs/REVIEW_01_personas.md` | Kết quả thẩm định của sáu persona và nhật ký áp dụng |
| `assets/img/` | Hình bìa, nền và outro cùng ảnh thu nhỏ và xem trước khi chia sẻ |
| `index.html` | Thông báo tạm — chuyển sang tập 01. Khi có tập 2 sẽ thay bằng trang mục lục |

## Hình

| Khóa | Kích thước | Vị trí |
|---|---|---|
| `cover_01` | 1920×1080 | Ảnh bìa bài — ném vòng (cọc cố định, vòng di chuyển) |
| `bg_01` | 1920×720 | Nền sau hero (không có nhân vật) |
| `sc_01_outro` | 1200×800 | Outro — trên bảng chỉ có hai thanh dài khác nhau |
| `cover_01_thumb` | 600×400 | Ảnh thu nhỏ mục lục |
| `cover_01_og` | 1200×630 | Xem trước khi chia sẻ |

Cả ba hình đều được làm theo phong cách pixel art RPG 16-bit. Hình được đặt ở `assets/img/` dạng WebP (tổng khoảng 574 KB) và HTML gọi bằng đường dẫn tương đối — phải chuyển cả HTML và thư mục `assets/` cùng nhau. Nếu không tải được hình, một khung thay thế có mô tả sẽ hiện ra nên chức năng trang không bị ảnh hưởng. 16 biểu cảm nhân vật được lấy từ bộ nhân vật và nhúng sẵn trong HTML (96px, khoảng 86 KB).

## Ghi chép kiểm tra

| Hạng mục | Kết quả |
|---|---|
| Lỗi console | 0 |
| Yêu cầu bên ngoài | Một phông chữ (IBM Plex Sans KR) |
| Kho lưu trữ trình duyệt | Dùng 0 |
| Khối dữ liệu | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` đều phân tích cú pháp thành công · 56 điểm·66 quan hệ · đứt quan hệ 0 · điểm cô lập 0 |
| Gói ZIP | Đạt — 12 tệp, kiểm tra nén không có lỗi |
| Tải hình | Đạt — cả ba hình hiển thị bình thường ở 390·1280px |
| Tràn ngang 390px | Đạt — trên Chrome thực tế `scrollWidth === 390`, 0 phần tử bị tràn (cũng không tràn ở 1280·768px) |
| Đánh giá persona | Trung bình sáu người **4.33** / 5.0 (trước khi áp dụng 3.25 → lần 1 3.92 → lần 2 4.33) |

## Giấy phép

Về tài liệu và mã nguồn, vui lòng liên hệ tác giả. **Tên, thiết lập và hình của nhân vật (Tiến sĩ·trợ lý Haru·Nhà nghiên cứu Ruồi giấm·AbaBot) thuộc về tác giả Ahn Sangsun và không được sử dụng khi chưa có sự cho phép.**

Thời điểm chuẩn 2026-11-20

---

<a id="uz"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Sogʻliqni saqlash statistikasi laboratoriyasi (health_stats_lab)

Sogʻliqni saqlash statistikasini mutaxassis boʻlmagan oʻquvchi oxirigacha oʻqiy oladigan qilib yaratilgan tadqiqot laboratoriyasi sharhlar paneli seriyasi. Har bir qism **tashqi kutubxonasiz yagona HTML fayl** boʻlib, ikki marta bosish bilan ochiladi.

Muallif: Ahn Sangsun ([tanishtiruv](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · M-Robo kompaniyasi rahbari

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi variantda koʻriladi.

- Tanlash: sahifa tepasidagi menyudagi 🌐 til tanlagichida yoki pastki oʻng burchakdagi 🌐 bannerda tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganingizda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtadi. Tarjima manziliga kirsangiz, shu holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Til fayli `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Mundarija

| Raqam | Sarlavha | Soha | Fayllar |
|---|---|---|---|
| 01 | Yangi dori qanday raqamlar bilan ruxsat oladi — klinik sinovlarning statistikasi va sun'iy intellekt | Statistika (asosiy) · sun'iy intellekt (yordamchi) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.uz.html) |

## 01-qism tarkibi

Preklinikadan 4-bosqich klinik kuzatuvgacha boʻlgan toʻsiqlarni koʻpaytirish tuzilmasi sifatida koʻrib chiqamiz, oʻtish va rad etishni ajratadigan statistik qaror qoidasini oʻrganamiz, keyin dispersiyasi nomaʼlum kichik namuna oʻrtachasini oʻzimiz hisoblaymiz. Oxirida sun'iy intellekt qoʻshilganda qaysi bosqich soddalashadi va qaysi biri oʻzgarmay qolishini ajratamiz.

| Bosqich | Nima qilamiz | Qoʻlda sinaladigan model |
|---|---|---|
| ① | Dori ishlab chiqish va klinik sinovlarning butun jarayoni | Toʻsiqdan oʻtish modeli — nomzodlar qayerda kamayadi |
| ② | Klinikada statistik gipoteza sinovi, voqealar soniga asoslangan loyiha | Qaror modeli — effekt kattaligi va namuna soni |
| ③ | Dispersiyasi nomaʼlum kichik namunada oʻrtacha bahosi (t taqsimot, 95% ishonch oraligʻi) | Halqa tashlash modeli — xuddi shu usul bilan 100 marta baholash |
| ④ | Kichik guruh tuzogʻi va asos foizi, belgisiz qidiruv | Nishon modeli · tartib xaritasi modeli · niqoblangan harfni tiklash modeli |
| ⑤ | Oldindan maʼlumotni muhrlangan tekshirish, sun'iy intellekt joriy etish bosqichlarini tahlil qilish | Muhrlangan baholash modeli |

- Bellashuv mavzusi: “Pandemiyaning dastlabki maʼlumoti bilan qochuvchi mutatsiyani oldindan nomlash mumkinmi” → natija **C (shartli)**, hukm kechiktirildi
- Sahifa oxirida qidiriladigan **bilimlar indeksi** (56 nuqta, 66 bogʻlanish) va **ontologiya va bibliografiya toʻplami** (12 fayldan iborat ZIP) mavjud

## Raqamlarni oʻqish qoidasi

- Ekrandagi simulyatsiya raqamlari barchasi **tasodifiy urugʻi qotirilgan tushuntirish modellari** boʻlib, haqiqiy oʻlchov natijalari emas. Har bir kanvada `Tushuntirish modeli · haqiqiy maʼlumot emas` belgisi bor.
- Faqat adabiyotdan olingan raqamlarga izoh raqami qoʻyilgan, pastki manbalar jadvalida asl havolalar bor.
- ③-bosqich misoli Pagano·Gauvreau, *Principles of Biostatistics* 2-nashri (Duxbury, 2000) ishonch oraligʻi bobidagi ‘Antacids and plasma aluminum level’ namunasi, µg/L birligi ham asl namunadagidek.
- Adabiyotlar roʻyxati 12 ta, ikkilamchi manba faqat 1 ta kompaniya keys maʼlumoti (izohda shunday yozilgan). Qolganlari ilmiy jurnal maqolalari, tashkilotlarning rasmiy matnlari va darsliklar.
- Bu omborning maʼlumotlari taʼlim uchun boʻlib, tibbiy yoki investitsion qarorlar uchun asos emas.

## Fayllar

| Fayllar | Mazmun |
|---|---|
| `01_clinical_stats_ai.html` | 01-qism asosiy matni (yagona HTML, tashqi soʻrov — bitta shrift) |
| `IMG_01_clinical_stats_ai.md` | Rasm ishlab chiqarish spetsifikatsiyasi — yangi chiziladigan 3 rasm uchun prompt va joriy etish tartibi |
| `COVER_01_clinical_stats_ai.md` | Maqola muqovasi koʻrsatmasi (koreyscha koʻrsatma + inglizcha prompt + olingandan keyingi tekshiruv roʻyxati) |
| `cover_manifest.json` | Muqova va sahna rasmlari, ontologiyadagi oʻrni, tarjima tillari holati |
| `docs/REVIEW_01_personas.md` | Olti persona tekshiruvi natijalari va joriy etish yozuvi |
| `assets/img/` | Muqova, fon va xulosa rasmlari hamda kichik rasm va ulashish oldindan koʻrinishi |
| `index.html` | Vaqtinchalik xabar — 01-qismga oʻting. 2-qism chiqqanda mundarija sahifasi bilan almashtiriladi |

## Rasm

| Kalit | Oʻlcham | Joy |
|---|---|---|
| `cover_01` | 1920×1080 | Maqola muqovasi — halqa tashlash (qoziq qotirilgan, halqa harakatlanadi) |
| `bg_01` | 1920×720 | Hero ortidagi fon (odam yoʻq) |
| `sc_01_outro` | 1200×800 | Xulosa — doskada uzunligi turli 2 ta chiziq xolos |
| `cover_01_thumb` | 600×400 | Mundarija kichik rasmi |
| `cover_01_og` | 1200×630 | Ulashish oldindan koʻrinishi |

Uchala rasm 16-bit RPG piksel-artda ishlangan. Rasmlar `assets/img/` ichida WebP (jami taxminan 574 KB) holda saqlanadi va HTMLda nisbiy yoʻl bilan chaqiriladi — HTML va `assets/` papkasi birga koʻchirilishi kerak. Rasm yuklanmasa, oʻrniga tavsifli oʻrin koʻrinadi, sahifa ishlashiga taʼsir qilmaydi. Qahramon mimikasining 16 varianti personajlar paketidan olinib HTML ichiga joylashtirilgan (96px, taxminan 86 KB).

## Tekshiruv yozuvi

| Band | Natija |
|---|---|
| Konsol xatolari | 0 |
| Tashqi soʻrovlar | Shrift (IBM Plex Sans KR) bitta |
| Brauzer xotirasi | Foydalanilmaydi (0) |
| Maʼlumot bloklari | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` barchasi parsing oʻtdi · nuqta 56·bogʻlanish 66 · uzilgan bogʻlanish 0 · yakka nuqta 0 |
| ZIP toʻplam | Oʻtdi — 12 fayl, arxiv tekshiruvida xato yoʻq |
| Rasmlarni yuklash | Oʻtdi — 390 va 1280px da uchala rasm ham toʻgʻri koʻrinadi |
| 390px da gorizontal chiqib ketish | Oʻtdi — haqiqiy Chrome da `scrollWidth === 390`, chiqib ketgan element 0 ta (1280 va 768px da ham chiqish yoʻq) |
| Persona bahosi | Olti kishi oʻrtachasi **4.33** / 5.0 (tuzatishdan oldin 3.25 → 1-tur 3.92 → 2-tur 4.33) |

## Litsenziya

Hujjat va kod uchun muallifga murojaat qiling. **Personajlar (doktor, yordamchi Haru, drosophila tadqiqotchisi, AbaBot) nomi, sozlamasi va rasmlari muallif Ahn Sangsunga tegishli va ruxsatsiz ishlatilishi mumkin emas.**

Hisob sanasi 2026-11-20

---

<a id="en"></a>

# Health Statistics Lab (health_stats_lab)

This is a series of lab commentary dashboards that make health statistics readable to non-specialists from start to finish. Each installment is a **single HTML file with no external libraries**, and opens with a double-click.

Written by Ahn Sangsun ([About](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · CEO, M-Robo Inc.

## Language

This series is available in the original Korean and in six translations.

- To choose: pick from the 🌐 language selector at the top of the page, or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, you are moved to that language version. If you arrive via a translated URL, it opens as-is.
- Append `?lang=en` (or similar) to the URL to open directly in that language.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Contents

| No. | Title | Field | Files |
|---|---|---|---|
| 01 | Does a new drug get approved by which numbers? — Statistics and AI in clinical trials | Statistics (lead) · Artificial intelligence (support) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.en.html) |

## Installment 01 contents

From preclinical work through post-marketing Phase 4, we treat the hurdles as a multiplication structure, learn the statistical decision rules that separate pass from fail, then compute by hand the mean of a small sample with unknown variance. Finally, when AI is added, we identify which steps become simpler and which remain unchanged.

| Stage | What it covers | Interactive model |
|---|---|---|
| ① | The whole process of drug development and clinical trials | Gate-passing model — where do candidates get reduced? |
| ② | Statistical hypothesis testing in clinical settings; design based on the number of events | Decision model — effect size and sample size |
| ③ | Estimating the mean of a small sample with unknown variance (t-distribution 95% confidence interval) | Ring-toss model — estimating 100 times with the same method |
| ④ | Subgroup traps, base rates, exploration without labels | Dart model · ranking map model · masked-position reconstruction model |
| ⑤ | Sealed verification of prior information; step-by-step analysis of AI adoption | Sealed scoring model |

- Showdown topic: "Can one pick out evasive variants early using only information from the start of a pandemic?" → Result **C (conditional)**, verdict withheld
- At the end of the page: a searchable **knowledge index** (56 points, 66 relations) and an **ontology & bibliography package** (ZIP of 12 files)

## How to read the numbers

- All simulation figures on screen are **illustrative models with fixed seeds**, not actual measurements. Each canvas is labeled `Illustrative model · not real data`.
- Only figures taken from the literature carry footnote numbers, and the source table in the footer links to the originals.
- The step ③ example is the "Antacids and plasma aluminum level" example from the confidence-interval chapter of Pagano & Gauvreau, *Principles of Biostatistics* (2nd ed., Duxbury, 2000); the unit µg/L is also the original example's unit.
- There are 12 references; only one is secondary material — a corporate case study (noted as such in the footnotes). The rest are journal articles, official institutional publications, and textbooks.
- The materials in this repository are for education and are not a basis for medical or investment decisions.

## Files

| Files | Content |
|---|---|
| `01_clinical_stats_ai.html` | Installment 01 body (single HTML; one external request for a font) |
| `IMG_01_clinical_stats_ai.md` | Image production spec — prompts for the three new illustrations and the integration steps |
| `COVER_01_clinical_stats_ai.md` | Cover prompt for the article (Korean instructions + English prompt + checklist after receiving) |
| `cover_manifest.json` | Cover and scene illustrations, ontology placement, translation language status |
| `docs/REVIEW_01_personas.md` | Review results and change log from six personas |
| `assets/img/` | Illustrations for cover, background, and outro, plus thumbnail and share preview |
| `index.html` | Temporary notice — go to installment 01. When installment 2 exists, this will be replaced by a contents page |

## Figure

| Key | Size | Placement |
|---|---|---|
| `cover_01` | 1920×1080 | Article cover — ring toss (peg is fixed, ring moves) |
| `bg_01` | 1920×720 | Background behind hero (no figures) |
| `sc_01_outro` | 1200×800 | Outro — just two bars of different length on a chalkboard |
| `cover_01_thumb` | 600×400 | Contents thumbnail |
| `cover_01_og` | 1200×630 | Share preview |

All three images were made as 16-bit RPG pixel art. The pictures are placed as WebP in `assets/img/` (about 574 KB total) and referenced by relative path from the HTML — the HTML and the `assets/` folder must be moved together. If an image fails to load, a fallback box with a description appears in its place, so page functionality is unaffected. The 16 character expressions were extracted from the character pack and embedded in the HTML (96px, about 86 KB).

## Check log

| Item | Result |
|---|---|
| Console errors | 0 |
| External requests | One font (IBM Plex Sans KR) |
| Browser storage | Used: 0 |
| Data blocks | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` all parse successfully · 56 points · 66 relations · 0 broken relations · 0 isolated points |
| Package ZIP | Pass — 12 files, archive check clean |
| Image loading | Pass — all three images display correctly at 390 and 1280px |
| 390px horizontal overflow | Pass — in actual Chrome `scrollWidth === 390`, 0 overflowing elements (no overflow at 1280 or 768px either) |
| Persona review | Average of six people **4.33** / 5.0 (before changes 3.25 → 1st round 3.92 → 2nd round 4.33) |

## License

Please contact the author about the documents and code. **The names, settings, and illustrations of the characters (the Doctor, the assistant Haru, the Fruit Fly Researcher, and AbaBot) belong to the rights holder, Ahn Sangsun, and may not be used without permission.**

As of 2026-11-20

---

<a id="zh"></a>

# 卫生统计研究室 (health_stats_lab)

这是一套研究室解读仪表板系列，让非专业读者也能读完卫生统计内容。每一篇都是**无需外部库的单一 HTML 文件**，双击即可打开。

撰文 · 安尚善（[简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)） · (株)M-Robo 代表

## 语言

本系列提供韩文原版及 6 种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次进入韩文页面时，若浏览器语言受支持，则会切换到对应语言版本。通过译文地址进入则直接打开。
- 在地址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## 目录

| 编号 | 标题 | 领域 | 文件 |
|---|---|---|---|
| 01 | 新药凭什么数字获批 — 临床试验的统计与 AI | 统计学（主）· 人工智能（辅） | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.zh.html) |

## 第 01 篇结构

从临床前到上市后 4 期的各道关卡，以乘法结构看待；学习区分通过与淘汰的统计判定规则；再直接计算事件数少的小样本的均值。最后引入 AI，分辨哪些环节因此变得简单、哪些环节依然保持原样。

| 步骤 | 内容 | 可操作的模型 |
|---|---|---|
| ① | 新药开发与临床试验的全流程 | 关卡通过模型 — 候选在哪里减少 |
| ② | 临床中的统计假设检验，基于事件数的设计 | 判定模型 — 效应量与样本量 |
| ③ | 小样本、方差未知时的均值估计（t 分布 95% 置信区间） | 套圈模型 — 用同一方法重复估计 100 次 |
| ④ | 亚组陷阱与基线率，无标签探索 | 飞镖模型 · 排序地图模型 · 遮字复原模型 |
| ⑤ | 事先信息封存验证，AI 引入各阶段分析 | 封存评分模型 |

- 对决主题：“仅凭疫情初期信息能否提前指认逃逸变异？” → 结果 **C（有条件）**，判定保留
- 页面末尾附有可搜索的**知识索引**（56 个点·66 个关系）以及**本体·文献包**（12 个文件的 ZIP）

## 如何读数字

- 画面中的模拟实验数值均为**固定随机种子的说明用模型**，并非实际测量值。每个画布上都标有 `说明用模型 · 非真实数据` 标记。
- 仅从文献引用的数值带有脚注编号，页脚来源表中提供原文链接。
- ③步示例取自 Pagano·Gauvreau, *Principles of Biostatistics*（第 2 版，Duxbury, 2000）置信区间章节的 “Antacids and plasma aluminum level” 例题，单位 µg/L 也是原例题的单位。
- 参考文献共 12 条，其中二手资料仅 1 条，即企业案例资料（正文脚注中已注明）。其余为学术期刊论文、机构官方文章及教材。
- 本仓库资料仅供教育用途，不作为医学判断或投资判断的依据。

## 文件

| 文件 | 内容 |
|---|---|
| `01_clinical_stats_ai.html` | 第 01 篇正文（单一 HTML，外部请求仅字体一个） |
| `IMG_01_clinical_stats_ai.md` | 图像制作说明书 — 待新绘 3 张图的提示词与采用流程 |
| `COVER_01_clinical_stats_ai.md` | 文章封面指令（韩文指令 + 英文提示词 + 收到后检查清单） |
| `cover_manifest.json` | 封面·场景图、本体位置、译文语言现状 |
| `docs/REVIEW_01_personas.md` | 六位人物角色的审阅结果与修改记录 |
| `assets/img/` | 封面·背景·结尾图及缩略图与分享预览 |
| `index.html` | 临时指引 — 前往第 01 篇。第 2 篇发布后将替换为目录页 |

## 图

| 键 | 尺寸 | 位置 |
|---|---|---|
| `cover_01` | 1920×1080 | 文章封面 — 套圈（桩子固定，圈会移动） |
| `bg_01` | 1920×720 | 首屏背景（无人物） |
| `sc_01_outro` | 1200×800 | 结尾 — 黑板上仅有两根长度不同的棍 |
| `cover_01_thumb` | 600×400 | 目录缩略图 |
| `cover_01_og` | 1200×630 | 分享预览 |

三张图均以 16 位 RPG 像素画制作。图片以 WebP 格式（合计约 574 KB）存于 `assets/img/`，HTML 通过相对路径调用——HTML 与 `assets/` 文件夹须一同搬移。若图片无法加载，会显示带说明的替代框，不影响页面功能。角色的 16 种表情取自角色包，已内嵌于 HTML 中（96px，约 86 KB）。

## 检查记录

| 项目 | 结果 |
|---|---|
| 控制台错误 | 0 |
| 外部请求 | 字体（IBM Plex Sans KR）一个 |
| 浏览器存储 | 使用 0 |
| 数据块 | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` 全部解析通过 · 点 56·关系 66 · 断开的关系 0 · 孤立点 0 |
| 包 ZIP | 通过 — 12 个文件，压缩检查无异常 |
| 图片加载 | 通过 — 390·1280px 下三张图均正常显示 |
| 390px 横向溢出 | 通过 — 在实际 Chrome 中 `scrollWidth === 390`，溢出元素 0 个（1280·768px 也无溢出） |
| 角色评审 | 六人平均 **4.33** / 5.0（修改前 3.25 → 第一轮 3.92 → 第二轮 4.33） |

## 许可协议

文档与代码请咨询作者。**角色（博士·助手 Haru·果蝇研究员·算盘宝）的名称、设定与图像归版权人安尚善所有，未经许可不得使用。**

截至 2026-11-20

---

<a id="ja"></a>

# 保健統計研究室 (health_stats_lab)

保健統計を非専門の読者が最後まで読めるようにする研究室の解説ダッシュボードシリーズです。各編は**外部ライブラリのない単一HTMLファイル**で、ダブルクリックで直接開けます。

文 · アン・サンソン ([紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (株)M-Robo 代表

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## 目次

| 番号 | タイトル | 分野 | ファイル |
|---|---|---|---|
| 01 | 新薬はどんな数字で承認されるのか — 臨床試験の統計とAI | 統計学(主) · 人工知能(補助) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.ja.html) |

## 01編の構成

前臨床から承認後の第4相までの関門を掛け算の構造として見て、通過・脱落を分ける統計的判定規則を学び、分散の分からない小標本の平均を実際に計算してみます。最後にAIを入れると、どの部分が単純になり、どこがそのまま残るのかを見分けます。

| 段階 | 扱う内容 | 直接いじるモデル |
|---|---|---|
| ① | 新薬開発と臨床試験の全過程 | 関門通過モデル — 候補はどこで減るのか |
| ② | 臨床での統計的仮説検定、事例数に基づく設計 | 判定モデル — 効果サイズと標本数 |
| ③ | 分散の分からない小標本の平均推定 (t分布95%信頼区間) | 輪投げモデル — 同じ方法で100回推定 |
| ④ | 下位集団の罠・基礎比率、ラベルなしの探索 | ダーツモデル · 順序地図モデル · 隠された場所の復元モデル |
| ⑤ | 事前情報の封印検証、AI導入段階ごとの分析 | 封印採点モデル |

- 対決テーマ: 「パンデミック初期の情報だけで回避変異を先に指名できるか」→ 結果 **C(条件付き)**、判定保留
- ページ末尾に検索可能な**知識索引** (点56・関係66) と**オントロジー・書誌パッケージ** (12ファイルのZIP) を収録

## 数字を読む規則

- 画面のシミュレーション数値はすべて**シードを固定した説明用モデル**で、実際の測定値ではありません。キャンバスごとに `説明用モデル・実データではない` の表示が付いています。
- 文献から取った数値だけに脚注番号が付き、末尾の出典表に原文リンクがあります。
- ③段階の例はPagano・Gauvreau, *Principles of Biostatistics* 第2版(Duxbury, 2000)の信頼区間の章にある 'Antacids and plasma aluminum level' の例題で、単位µg/Lも原例題の単位です。
- 参考文献は12件で、二次資料は企業の事例資料1件だけです(脚注にそう書いています)。残りは学術誌の論文・機関の公式文書・教科書です。
- このリポジトリの資料は教育用で、医学的判断や投資判断の根拠ではありません。

## ファイル

| ファイル | 内容 |
|---|---|
| `01_clinical_stats_ai.html` | 01編本文 (単一HTML、外部リクエストはフォント1つ) |
| `IMG_01_clinical_stats_ai.md` | 画像制作仕様書 — 新たに描く絵3枚のプロンプトと反映手順 |
| `COVER_01_clinical_stats_ai.md` | 記事の表紙指示文 (韓国語の指示 + 英語プロンプト + 受け取った後の点検リスト) |
| `cover_manifest.json` | 表紙・場面の絵、オントロジーの位置、翻訳言語の状況 |
| `docs/REVIEW_01_personas.md` | ペルソナ6名の検収結果と反映記録 |
| `assets/img/` | 表紙・背景・アウトロの絵とサムネイル・共有プレビュー |
| `index.html` | 仮の案内 — 01編へ移動。2編ができたら目次ページに置き換えます |

## 図

| キー | サイズ | 位置 |
|---|---|---|
| `cover_01` | 1920×1080 | 記事の表紙 — 輪投げ(杭は固定、輪が動く) |
| `bg_01` | 1920×720 | ヒーローの後ろの背景 (人物なし) |
| `sc_01_outro` | 1200×800 | アウトロ — 黒板に長さの違う棒が2本あるだけ |
| `cover_01_thumb` | 600×400 | 目次のサムネイル |
| `cover_01_og` | 1200×630 | 共有プレビュー |

3枚とも16ビットRPGのドット絵で制作しました。絵は `assets/img/` にWebP(合計約574 KB)で置き、HTMLから相対パスで呼び出しています — HTMLと `assets/` フォルダは一緒に移動する必要があります。絵が読み込めない場合は説明入りの代替ボックスが代わりに表示されるので、ページの機能には影響しません。キャラクターの表情16種はキャラクターパックから抜き出し、HTMLに埋め込みました(96px、約86 KB)。

## 点検記録

| 項目 | 結果 |
|---|---|
| コンソールエラー | 0 |
| 外部リクエスト | フォント(IBM Plex Sans KR) 1つ |
| ブラウザ保存領域 | 使用 0 |
| データブロック | `kg-raw`・`kg-ld`・`refs-csl`・`page-meta` すべて解析OK · 点56・関係66 · 途切れた関係0 · 孤立点0 |
| パッケージZIP | 合格 — 12ファイル、圧縮検査に異常なし |
| 絵の読み込み | 合格 — 390・1280pxで3枚とも正常に表示 |
| 390pxで横あふれ | 合格 — 実際のChromeで `scrollWidth === 390`、あふれる要素0個 (1280・768pxでもあふれなし) |
| ペルソナ評価 | 6名の平均 **4.33** / 5.0 (反映前 3.25 → 1次 3.92 → 2次 4.33) |

## ライセンス

文書とコードは著者にお問い合わせください。**キャラクター(博士・助手ハル・ショウジョウバエ研究員・アバボット)の名前・設定・絵は著作権者のアン・サンソンに帰属し、許可なく使用できません。**

基準時点 2026-11-20

---

<a id="uz"></a>

# Sogʻliqni saqlash statistikasi laboratoriyasi (health_stats_lab)

Sogʻliqni saqlash statistikasini mutaxassis boʻlmagan oʻquvchi oxirigacha oʻqiy oladigan qilib yaratilgan tadqiqot laboratoriyasi sharhlar paneli seriyasi. Har bir qism **tashqi kutubxonasiz yagona HTML fayl** boʻlib, ikki marta bosish bilan ochiladi.

Muallif: Ahn Sangsun ([tanishtiruv](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · M-Robo kompaniyasi rahbari

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi variantda koʻriladi.

- Tanlash: sahifa tepasidagi menyudagi 🌐 til tanlagichida yoki pastki oʻng burchakdagi 🌐 bannerda tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganingizda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtadi. Tarjima manziliga kirsangiz, shu holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Til fayli `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Mundarija

| Raqam | Sarlavha | Soha | Fayllar |
|---|---|---|---|
| 01 | Yangi dori qanday raqamlar bilan ruxsat oladi — klinik sinovlarning statistikasi va sun'iy intellekt | Statistika (asosiy) · sun'iy intellekt (yordamchi) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.uz.html) |

## 01-qism tarkibi

Preklinikadan 4-bosqich klinik kuzatuvgacha boʻlgan toʻsiqlarni koʻpaytirish tuzilmasi sifatida koʻrib chiqamiz, oʻtish va rad etishni ajratadigan statistik qaror qoidasini oʻrganamiz, keyin dispersiyasi nomaʼlum kichik namuna oʻrtachasini oʻzimiz hisoblaymiz. Oxirida sun'iy intellekt qoʻshilganda qaysi bosqich soddalashadi va qaysi biri oʻzgarmay qolishini ajratamiz.

| Bosqich | Nima qilamiz | Qoʻlda sinaladigan model |
|---|---|---|
| ① | Dori ishlab chiqish va klinik sinovlarning butun jarayoni | Toʻsiqdan oʻtish modeli — nomzodlar qayerda kamayadi |
| ② | Klinikada statistik gipoteza sinovi, voqealar soniga asoslangan loyiha | Qaror modeli — effekt kattaligi va namuna soni |
| ③ | Dispersiyasi nomaʼlum kichik namunada oʻrtacha bahosi (t taqsimot, 95% ishonch oraligʻi) | Halqa tashlash modeli — xuddi shu usul bilan 100 marta baholash |
| ④ | Kichik guruh tuzogʻi va asos foizi, belgisiz qidiruv | Nishon modeli · tartib xaritasi modeli · niqoblangan harfni tiklash modeli |
| ⑤ | Oldindan maʼlumotni muhrlangan tekshirish, sun'iy intellekt joriy etish bosqichlarini tahlil qilish | Muhrlangan baholash modeli |

- Bellashuv mavzusi: “Pandemiyaning dastlabki maʼlumoti bilan qochuvchi mutatsiyani oldindan nomlash mumkinmi” → natija **C (shartli)**, hukm kechiktirildi
- Sahifa oxirida qidiriladigan **bilimlar indeksi** (56 nuqta, 66 bogʻlanish) va **ontologiya va bibliografiya toʻplami** (12 fayldan iborat ZIP) mavjud

## Raqamlarni oʻqish qoidasi

- Ekrandagi simulyatsiya raqamlari barchasi **tasodifiy urugʻi qotirilgan tushuntirish modellari** boʻlib, haqiqiy oʻlchov natijalari emas. Har bir kanvada `Tushuntirish modeli · haqiqiy maʼlumot emas` belgisi bor.
- Faqat adabiyotdan olingan raqamlarga izoh raqami qoʻyilgan, pastki manbalar jadvalida asl havolalar bor.
- ③-bosqich misoli Pagano·Gauvreau, *Principles of Biostatistics* 2-nashri (Duxbury, 2000) ishonch oraligʻi bobidagi ‘Antacids and plasma aluminum level’ namunasi, µg/L birligi ham asl namunadagidek.
- Adabiyotlar roʻyxati 12 ta, ikkilamchi manba faqat 1 ta kompaniya keys maʼlumoti (izohda shunday yozilgan). Qolganlari ilmiy jurnal maqolalari, tashkilotlarning rasmiy matnlari va darsliklar.
- Bu omborning maʼlumotlari taʼlim uchun boʻlib, tibbiy yoki investitsion qarorlar uchun asos emas.

## Fayllar

| Fayllar | Mazmun |
|---|---|
| `01_clinical_stats_ai.html` | 01-qism asosiy matni (yagona HTML, tashqi soʻrov — bitta shrift) |
| `IMG_01_clinical_stats_ai.md` | Rasm ishlab chiqarish spetsifikatsiyasi — yangi chiziladigan 3 rasm uchun prompt va joriy etish tartibi |
| `COVER_01_clinical_stats_ai.md` | Maqola muqovasi koʻrsatmasi (koreyscha koʻrsatma + inglizcha prompt + olingandan keyingi tekshiruv roʻyxati) |
| `cover_manifest.json` | Muqova va sahna rasmlari, ontologiyadagi oʻrni, tarjima tillari holati |
| `docs/REVIEW_01_personas.md` | Olti persona tekshiruvi natijalari va joriy etish yozuvi |
| `assets/img/` | Muqova, fon va xulosa rasmlari hamda kichik rasm va ulashish oldindan koʻrinishi |
| `index.html` | Vaqtinchalik xabar — 01-qismga oʻting. 2-qism chiqqanda mundarija sahifasi bilan almashtiriladi |

## Rasm

| Kalit | Oʻlcham | Joy |
|---|---|---|
| `cover_01` | 1920×1080 | Maqola muqovasi — halqa tashlash (qoziq qotirilgan, halqa harakatlanadi) |
| `bg_01` | 1920×720 | Hero ortidagi fon (odam yoʻq) |
| `sc_01_outro` | 1200×800 | Xulosa — doskada uzunligi turli 2 ta chiziq xolos |
| `cover_01_thumb` | 600×400 | Mundarija kichik rasmi |
| `cover_01_og` | 1200×630 | Ulashish oldindan koʻrinishi |

Uchala rasm 16-bit RPG piksel-artda ishlangan. Rasmlar `assets/img/` ichida WebP (jami taxminan 574 KB) holda saqlanadi va HTMLda nisbiy yoʻl bilan chaqiriladi — HTML va `assets/` papkasi birga koʻchirilishi kerak. Rasm yuklanmasa, oʻrniga tavsifli oʻrin koʻrinadi, sahifa ishlashiga taʼsir qilmaydi. Qahramon mimikasining 16 varianti personajlar paketidan olinib HTML ichiga joylashtirilgan (96px, taxminan 86 KB).

## Tekshiruv yozuvi

| Band | Natija |
|---|---|
| Konsol xatolari | 0 |
| Tashqi soʻrovlar | Shrift (IBM Plex Sans KR) bitta |
| Brauzer xotirasi | Foydalanilmaydi (0) |
| Maʼlumot bloklari | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` barchasi parsing oʻtdi · nuqta 56·bogʻlanish 66 · uzilgan bogʻlanish 0 · yakka nuqta 0 |
| ZIP toʻplam | Oʻtdi — 12 fayl, arxiv tekshiruvida xato yoʻq |
| Rasmlarni yuklash | Oʻtdi — 390 va 1280px da uchala rasm ham toʻgʻri koʻrinadi |
| 390px da gorizontal chiqib ketish | Oʻtdi — haqiqiy Chrome da `scrollWidth === 390`, chiqib ketgan element 0 ta (1280 va 768px da ham chiqish yoʻq) |
| Persona bahosi | Olti kishi oʻrtachasi **4.33** / 5.0 (tuzatishdan oldin 3.25 → 1-tur 3.92 → 2-tur 4.33) |

## Litsenziya

Hujjat va kod uchun muallifga murojaat qiling. **Personajlar (doktor, yordamchi Haru, drosophila tadqiqotchisi, AbaBot) nomi, sozlamasi va rasmlari muallif Ahn Sangsunga tegishli va ruxsatsiz ishlatilishi mumkin emas.**

Hisob sanasi 2026-11-20

---

<a id="ru"></a>

# Лаборатория статистики здоровья (health_stats_lab)

Серия исследовательских панелей объяснений, которая помогает читателю без специальной подготовки дочитать статистику здоровья до конца. Каждый выпуск — **один HTML-файл без внешних библиотек**, открывается двойным щелчком.

Текст · Ан Сансун ([о себе](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · генеральный директор M-Robo

## Язык

Эта серия доступна на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 языка или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом заходе на корейскую страницу, если язык браузера поддерживается, страница перейдёт на соответствующую языковую версию. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы открыть сразу на нужном языке, добавьте к адресу что-то вроде `?lang=en`.
- Имя языкового файла имеет вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Оглавление

| Номер | Название | Область | Файлы |
|---|---|---|---|
| 01 | Какими числами одобряют новый препарат — статистика клинических испытаний и ИИ | Статистика (основа) · искусственный интеллект (вспомогательно) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.ru.html) |

## Состав выпуска 01

Рассматриваем этапы от доклинических исследований до постмаркетингового наблюдения фазы 4 как произведение вероятностей, изучаем статистические правила, по которым решается прохождение и отсев, затем сами вычисляем среднее по малой выборке с неизвестной дисперсией. В конце добавляем ИИ и выясняем, на каких этапах он упрощает работу, а где ничего не меняется.

| Этап | Что разбираем | Модель, с которой можно работать |
|---|---|---|
| ① | Весь путь разработки лекарства и клинических испытаний | Модель прохождения барьеров — где отсеиваются кандидаты |
| ② | Статистическая проверка гипотез в клинике, планирование по числу событий | Модель решения — размер эффекта и размер выборки |
| ③ | Оценка среднего по малой выборке с неизвестной дисперсией (95% доверительный интервал по t-распределению) | Модель бросания колец — 100 оценок тем же методом |
| ④ | Ловушки подгрупп, базовый уровень, поиск без меток | Модель дартса · модель карты порядка · модель восстановления закрытого символа |
| ⑤ | Проверка с запечатанной предварительной информацией, анализ по этапам внедрения ИИ | Модель запечатанной оценки |

- Тема поединка: «Можно ли по начальной информации пандемии заранее указать вариант, уходящий от иммунитета» → итог **C (условно)**, вердикт отложен
- В конце страницы: ищущийся **указатель знаний** (56 точек, 66 связей) и **пакет онтологии и библиографии** (ZIP из 12 файлов)

## Правила чтения чисел

- Все числа модельных экспериментов на экране — **объяснительная модель с фиксированным seed**, а не реальные измерения. На каждом холсте стоит метка `Учебная модель · не реальные данные`.
- Снабжены сносками номера только числа, взятые из литературы; в таблице источников внизу есть ссылки на оригиналы.
- Пример шага ③ — «Antacids and plasma aluminum level» из главы о доверительных интервалах в Pagano и Gauvreau, *Principles of Biostatistics*, 2-е изд. (Duxbury, 2000); единица µg/L тоже из исходного примера.
- В списке 12 источников, из них только 1 вторичный — кейс-материал компании (в сноске так и указано). Остальное — научные статьи, официальные тексты учреждений и учебники.
- Материалы этого репозитория предназначены для обучения и не являются основанием для медицинских или инвестиционных решений.

## Файлы

| Файлы | Содержание |
|---|---|
| `01_clinical_stats_ai.html` | Текст выпуска 01 (один HTML, внешний запрос только для одного шрифта) |
| `IMG_01_clinical_stats_ai.md` | Спецификация иллюстраций — промпты трёх новых рисунков и порядок внедрения |
| `COVER_01_clinical_stats_ai.md` | Инструкция для обложки статьи (инструкция на корейском + промпт на английском + список проверки после получения) |
| `cover_manifest.json` | Обложка и сценические иллюстрации, положение в онтологии, состояние переводов |
| `docs/REVIEW_01_personas.md` | Результаты проверки шестью персонажами и журнал внесённых правок |
| `assets/img/` | Иллюстрации для обложки, фона и концовки, миниатюры и превью для публикации |
| `index.html` | Временная подсказка — переход к выпуску 01. Когда появится выпуск 2, страница оглавления заменит её |

## Рисунок

| Ключ | Размер | Место |
|---|---|---|
| `cover_01` | 1920×1080 | Обложка статьи — бросание колец (колышек неподвижен, кольцо двигается) |
| `bg_01` | 1920×720 | Фон за героем (без людей) |
| `sc_01_outro` | 1200×800 | Концовка — на доске только две палочки разной длины |
| `cover_01_thumb` | 600×400 | Миниатюра в оглавлении |
| `cover_01_og` | 1200×630 | Превью для публикации |

Все три рисунка выполнены в пиксель-арте 16-бит RPG. Рисунки лежат в `assets/img/` в формате WebP (всего около 574 KB), и HTML подгружает их по относительному пути — HTML и папку `assets/` нужно переносить вместе. Если рисунок не загрузился, вместо него появляется блок с описанием, на работу страницы это не влияет. 16 выражений персонажей взяты из набора персонажей и встроены в HTML (96px, около 86 KB).

## Журнал проверок

| Пункт | Результат |
|---|---|
| Ошибки консоли | 0 |
| Внешние запросы | Один шрифт (IBM Plex Sans KR) |
| Хранилище браузера | Не используется (0) |
| Блоки данных | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` все разбираются · 56 точек, 66 связей · разорванных связей 0 · изолированных точек 0 |
| ZIP пакета | Пройдено — 12 файлов, ошибок сжатия нет |
| Загрузка рисунков | Пройдено — все три рисунка отображаются корректно при 390 и 1280px |
| Горизонтальный выход за 390px | Пройдено — в реальном Chrome `scrollWidth === 390`, элементов за пределами 0 (при 1280 и 768px тоже без выхода) |
| Оценка персонажами | Среднее по шести персонажам **4.33** / 5.0 (до правок 3.25 → 1-я правка 3.92 → 2-я правка 4.33) |

## Лицензия

По документам и коду обращайтесь к автору. **Имена, описания и изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот) принадлежат автору Ан Сансуну и не могут использоваться без разрешения.**

Состояние на 2026-11-20

---

<a id="vi"></a>

# Phòng thí nghiệm Thống kê y tế (health_stats_lab)

Đây là loạt bảng điều khiển giải thích của phòng thí nghiệm nhằm giúp người không chuyên đọc hết thống kê y tế. Mỗi phần là **một tệp HTML đơn không cần thư viện ngoài**, nhấp đúp là mở được ngay.

Viết bởi Ahn Sangsun ([giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · Giám đốc điều hành M-Robo

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: dùng ô 🌐 chọn ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Mục lục

| Số | Tiêu đề | Lĩnh vực | Tệp |
|---|---|---|---|
| 01 | Thuốc mới được phê duyệt bằng những con số nào — thống kê thử nghiệm lâm sàng và AI | Thống kê học (chính) · Trí tuệ nhân tạo (hỗ trợ) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.vi.html) |

## Cấu trúc tập 01

Xem các cửa ải từ tiền lâm sàng đến pha 4 sau phê duyệt như một cấu trúc nhân, học các quy tắc phán định thống kê để đạt hay trượt, rồi tự tính trung bình của mẫu nhỏ khi chưa biết phương sai. Cuối cùng, khi đưa AI vào, ta xác định được chỗ nào trở nên đơn giản và chỗ nào vẫn giữ nguyên.

| Giai đoạn | Đối tượng | Mô hình có thể thao tác trực tiếp |
|---|---|---|
| ① | Toàn bộ quy trình phát triển thuốc và thử nghiệm lâm sàng | Mô hình qua cửa — ứng viên giảm ở đâu |
| ② | Kiểm định giả thuyết thống kê trong lâm sàng, thiết kế dựa trên số sự kiện | Mô hình phán định — kích thước hiệu quả và cỡ mẫu |
| ③ | Ước lượng trung bình mẫu nhỏ khi chưa biết phương sai (khoảng tin cậy 95% theo phân phối t) | Mô hình ném vòng — ước lượng 100 lần theo cùng một cách |
| ④ | Bẫy nhóm con, tỷ lệ nền, tìm kiếm không nhãn | Mô hình phi tiêu · mô hình bản đồ trình tự · mô hình khôi phục vị trí bị che |
| ⑤ | Kiểm chứng bịt kín thông tin trước, phân tích từng giai đoạn khi đưa AI vào | Mô hình chấm điểm niêm phong |

- Chủ đề đối đầu: “Có thể nhận diện trước biến thể né tránh chỉ từ thông tin giai đoạn đầu đại dịch không” → kết quả **C (có điều kiện)**, hoãn phán định
- Cuối trang có **chỉ mục tri thức** (56 điểm · 66 quan hệ) có thể tìm kiếm và **gói bản thể học · thư mục** (ZIP 12 tệp)

## Quy tắc đọc số liệu

- Mọi số liệu mô phỏng trên màn hình đều là **mô hình minh họa với seed cố định**, không phải giá trị đo thật. Mỗi canvas đều có nhãn `mô hình minh họa · không phải dữ liệu thật`.
- Chỉ những số lấy từ tài liệu mới có số chú thích, và bảng nguồn ở chân trang có liên kết nguyên văn.
- Ví dụ bước ③ là ví dụ “Antacids and plasma aluminum level” trong chương khoảng tin cậy của Pagano·Gauvreau, *Principles of Biostatistics* ấn bản 2 (Duxbury, 2000), và đơn vị µg/L cũng là đơn vị của ví dụ gốc.
- Tài liệu tham khảo gồm 12 mục, trong đó nguồn thứ cấp chỉ có 1 mục là tài liệu tình huống doanh nghiệp (đã ghi rõ trong chú thích). Phần còn lại là bài báo học thuật, bài công bố chính thức của tổ chức, và giáo trình.
- Tài liệu trong kho này chỉ phục vụ giáo dục và không phải căn cứ cho phán đoán y khoa hay đầu tư.

## Tệp

| Tệp | Nội dung |
|---|---|
| `01_clinical_stats_ai.html` | Tập 01 nội dung (HTML đơn, chỉ một yêu cầu bên ngoài là phông chữ) |
| `IMG_01_clinical_stats_ai.md` | Đặc tả sản xuất hình ảnh — prompt của 3 hình mới cần vẽ và quy trình áp dụng |
| `COVER_01_clinical_stats_ai.md` | Chỉ dẫn ảnh bìa bài (chỉ dẫn tiếng Hàn + prompt tiếng Anh + danh sách kiểm tra sau khi nhận) |
| `cover_manifest.json` | Hình bìa và cảnh, vị trí trong ontology, tình trạng ngôn ngữ bản dịch |
| `docs/REVIEW_01_personas.md` | Kết quả thẩm định của sáu persona và nhật ký áp dụng |
| `assets/img/` | Hình bìa, nền và outro cùng ảnh thu nhỏ và xem trước khi chia sẻ |
| `index.html` | Thông báo tạm — chuyển sang tập 01. Khi có tập 2 sẽ thay bằng trang mục lục |

## Hình

| Khóa | Kích thước | Vị trí |
|---|---|---|
| `cover_01` | 1920×1080 | Ảnh bìa bài — ném vòng (cọc cố định, vòng di chuyển) |
| `bg_01` | 1920×720 | Nền sau hero (không có nhân vật) |
| `sc_01_outro` | 1200×800 | Outro — trên bảng chỉ có hai thanh dài khác nhau |
| `cover_01_thumb` | 600×400 | Ảnh thu nhỏ mục lục |
| `cover_01_og` | 1200×630 | Xem trước khi chia sẻ |

Cả ba hình đều được làm theo phong cách pixel art RPG 16-bit. Hình được đặt ở `assets/img/` dạng WebP (tổng khoảng 574 KB) và HTML gọi bằng đường dẫn tương đối — phải chuyển cả HTML và thư mục `assets/` cùng nhau. Nếu không tải được hình, một khung thay thế có mô tả sẽ hiện ra nên chức năng trang không bị ảnh hưởng. 16 biểu cảm nhân vật được lấy từ bộ nhân vật và nhúng sẵn trong HTML (96px, khoảng 86 KB).

## Ghi chép kiểm tra

| Hạng mục | Kết quả |
|---|---|
| Lỗi console | 0 |
| Yêu cầu bên ngoài | Một phông chữ (IBM Plex Sans KR) |
| Kho lưu trữ trình duyệt | Dùng 0 |
| Khối dữ liệu | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` đều phân tích cú pháp thành công · 56 điểm·66 quan hệ · đứt quan hệ 0 · điểm cô lập 0 |
| Gói ZIP | Đạt — 12 tệp, kiểm tra nén không có lỗi |
| Tải hình | Đạt — cả ba hình hiển thị bình thường ở 390·1280px |
| Tràn ngang 390px | Đạt — trên Chrome thực tế `scrollWidth === 390`, 0 phần tử bị tràn (cũng không tràn ở 1280·768px) |
| Đánh giá persona | Trung bình sáu người **4.33** / 5.0 (trước khi áp dụng 3.25 → lần 1 3.92 → lần 2 4.33) |

## Giấy phép

Về tài liệu và mã nguồn, vui lòng liên hệ tác giả. **Tên, thiết lập và hình của nhân vật (Tiến sĩ·trợ lý Haru·Nhà nghiên cứu Ruồi giấm·AbaBot) thuộc về tác giả Ahn Sangsun và không được sử dụng khi chưa có sự cho phép.**

Thời điểm chuẩn 2026-11-20

---

<a id="ru"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Лаборатория статистики здоровья (health_stats_lab)

Серия исследовательских панелей объяснений, которая помогает читателю без специальной подготовки дочитать статистику здоровья до конца. Каждый выпуск — **один HTML-файл без внешних библиотек**, открывается двойным щелчком.

Текст · Ан Сансун ([о себе](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · генеральный директор M-Robo

## Язык

Эта серия доступна на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 языка или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом заходе на корейскую страницу, если язык браузера поддерживается, страница перейдёт на соответствующую языковую версию. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы открыть сразу на нужном языке, добавьте к адресу что-то вроде `?lang=en`.
- Имя языкового файла имеет вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Оглавление

| Номер | Название | Область | Файлы |
|---|---|---|---|
| 01 | Какими числами одобряют новый препарат — статистика клинических испытаний и ИИ | Статистика (основа) · искусственный интеллект (вспомогательно) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.ru.html) |

## Состав выпуска 01

Рассматриваем этапы от доклинических исследований до постмаркетингового наблюдения фазы 4 как произведение вероятностей, изучаем статистические правила, по которым решается прохождение и отсев, затем сами вычисляем среднее по малой выборке с неизвестной дисперсией. В конце добавляем ИИ и выясняем, на каких этапах он упрощает работу, а где ничего не меняется.

| Этап | Что разбираем | Модель, с которой можно работать |
|---|---|---|
| ① | Весь путь разработки лекарства и клинических испытаний | Модель прохождения барьеров — где отсеиваются кандидаты |
| ② | Статистическая проверка гипотез в клинике, планирование по числу событий | Модель решения — размер эффекта и размер выборки |
| ③ | Оценка среднего по малой выборке с неизвестной дисперсией (95% доверительный интервал по t-распределению) | Модель бросания колец — 100 оценок тем же методом |
| ④ | Ловушки подгрупп, базовый уровень, поиск без меток | Модель дартса · модель карты порядка · модель восстановления закрытого символа |
| ⑤ | Проверка с запечатанной предварительной информацией, анализ по этапам внедрения ИИ | Модель запечатанной оценки |

- Тема поединка: «Можно ли по начальной информации пандемии заранее указать вариант, уходящий от иммунитета» → итог **C (условно)**, вердикт отложен
- В конце страницы: ищущийся **указатель знаний** (56 точек, 66 связей) и **пакет онтологии и библиографии** (ZIP из 12 файлов)

## Правила чтения чисел

- Все числа модельных экспериментов на экране — **объяснительная модель с фиксированным seed**, а не реальные измерения. На каждом холсте стоит метка `Учебная модель · не реальные данные`.
- Снабжены сносками номера только числа, взятые из литературы; в таблице источников внизу есть ссылки на оригиналы.
- Пример шага ③ — «Antacids and plasma aluminum level» из главы о доверительных интервалах в Pagano и Gauvreau, *Principles of Biostatistics*, 2-е изд. (Duxbury, 2000); единица µg/L тоже из исходного примера.
- В списке 12 источников, из них только 1 вторичный — кейс-материал компании (в сноске так и указано). Остальное — научные статьи, официальные тексты учреждений и учебники.
- Материалы этого репозитория предназначены для обучения и не являются основанием для медицинских или инвестиционных решений.

## Файлы

| Файлы | Содержание |
|---|---|
| `01_clinical_stats_ai.html` | Текст выпуска 01 (один HTML, внешний запрос только для одного шрифта) |
| `IMG_01_clinical_stats_ai.md` | Спецификация иллюстраций — промпты трёх новых рисунков и порядок внедрения |
| `COVER_01_clinical_stats_ai.md` | Инструкция для обложки статьи (инструкция на корейском + промпт на английском + список проверки после получения) |
| `cover_manifest.json` | Обложка и сценические иллюстрации, положение в онтологии, состояние переводов |
| `docs/REVIEW_01_personas.md` | Результаты проверки шестью персонажами и журнал внесённых правок |
| `assets/img/` | Иллюстрации для обложки, фона и концовки, миниатюры и превью для публикации |
| `index.html` | Временная подсказка — переход к выпуску 01. Когда появится выпуск 2, страница оглавления заменит её |

## Рисунок

| Ключ | Размер | Место |
|---|---|---|
| `cover_01` | 1920×1080 | Обложка статьи — бросание колец (колышек неподвижен, кольцо двигается) |
| `bg_01` | 1920×720 | Фон за героем (без людей) |
| `sc_01_outro` | 1200×800 | Концовка — на доске только две палочки разной длины |
| `cover_01_thumb` | 600×400 | Миниатюра в оглавлении |
| `cover_01_og` | 1200×630 | Превью для публикации |

Все три рисунка выполнены в пиксель-арте 16-бит RPG. Рисунки лежат в `assets/img/` в формате WebP (всего около 574 KB), и HTML подгружает их по относительному пути — HTML и папку `assets/` нужно переносить вместе. Если рисунок не загрузился, вместо него появляется блок с описанием, на работу страницы это не влияет. 16 выражений персонажей взяты из набора персонажей и встроены в HTML (96px, около 86 KB).

## Журнал проверок

| Пункт | Результат |
|---|---|
| Ошибки консоли | 0 |
| Внешние запросы | Один шрифт (IBM Plex Sans KR) |
| Хранилище браузера | Не используется (0) |
| Блоки данных | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` все разбираются · 56 точек, 66 связей · разорванных связей 0 · изолированных точек 0 |
| ZIP пакета | Пройдено — 12 файлов, ошибок сжатия нет |
| Загрузка рисунков | Пройдено — все три рисунка отображаются корректно при 390 и 1280px |
| Горизонтальный выход за 390px | Пройдено — в реальном Chrome `scrollWidth === 390`, элементов за пределами 0 (при 1280 и 768px тоже без выхода) |
| Оценка персонажами | Среднее по шести персонажам **4.33** / 5.0 (до правок 3.25 → 1-я правка 3.92 → 2-я правка 4.33) |

## Лицензия

По документам и коду обращайтесь к автору. **Имена, описания и изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот) принадлежат автору Ан Сансуну и не могут использоваться без разрешения.**

Состояние на 2026-11-20

---

<a id="en"></a>

# Health Statistics Lab (health_stats_lab)

This is a series of lab commentary dashboards that make health statistics readable to non-specialists from start to finish. Each installment is a **single HTML file with no external libraries**, and opens with a double-click.

Written by Ahn Sangsun ([About](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · CEO, M-Robo Inc.

## Language

This series is available in the original Korean and in six translations.

- To choose: pick from the 🌐 language selector at the top of the page, or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, you are moved to that language version. If you arrive via a translated URL, it opens as-is.
- Append `?lang=en` (or similar) to the URL to open directly in that language.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Contents

| No. | Title | Field | Files |
|---|---|---|---|
| 01 | Does a new drug get approved by which numbers? — Statistics and AI in clinical trials | Statistics (lead) · Artificial intelligence (support) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.en.html) |

## Installment 01 contents

From preclinical work through post-marketing Phase 4, we treat the hurdles as a multiplication structure, learn the statistical decision rules that separate pass from fail, then compute by hand the mean of a small sample with unknown variance. Finally, when AI is added, we identify which steps become simpler and which remain unchanged.

| Stage | What it covers | Interactive model |
|---|---|---|
| ① | The whole process of drug development and clinical trials | Gate-passing model — where do candidates get reduced? |
| ② | Statistical hypothesis testing in clinical settings; design based on the number of events | Decision model — effect size and sample size |
| ③ | Estimating the mean of a small sample with unknown variance (t-distribution 95% confidence interval) | Ring-toss model — estimating 100 times with the same method |
| ④ | Subgroup traps, base rates, exploration without labels | Dart model · ranking map model · masked-position reconstruction model |
| ⑤ | Sealed verification of prior information; step-by-step analysis of AI adoption | Sealed scoring model |

- Showdown topic: "Can one pick out evasive variants early using only information from the start of a pandemic?" → Result **C (conditional)**, verdict withheld
- At the end of the page: a searchable **knowledge index** (56 points, 66 relations) and an **ontology & bibliography package** (ZIP of 12 files)

## How to read the numbers

- All simulation figures on screen are **illustrative models with fixed seeds**, not actual measurements. Each canvas is labeled `Illustrative model · not real data`.
- Only figures taken from the literature carry footnote numbers, and the source table in the footer links to the originals.
- The step ③ example is the "Antacids and plasma aluminum level" example from the confidence-interval chapter of Pagano & Gauvreau, *Principles of Biostatistics* (2nd ed., Duxbury, 2000); the unit µg/L is also the original example's unit.
- There are 12 references; only one is secondary material — a corporate case study (noted as such in the footnotes). The rest are journal articles, official institutional publications, and textbooks.
- The materials in this repository are for education and are not a basis for medical or investment decisions.

## Files

| Files | Content |
|---|---|
| `01_clinical_stats_ai.html` | Installment 01 body (single HTML; one external request for a font) |
| `IMG_01_clinical_stats_ai.md` | Image production spec — prompts for the three new illustrations and the integration steps |
| `COVER_01_clinical_stats_ai.md` | Cover prompt for the article (Korean instructions + English prompt + checklist after receiving) |
| `cover_manifest.json` | Cover and scene illustrations, ontology placement, translation language status |
| `docs/REVIEW_01_personas.md` | Review results and change log from six personas |
| `assets/img/` | Illustrations for cover, background, and outro, plus thumbnail and share preview |
| `index.html` | Temporary notice — go to installment 01. When installment 2 exists, this will be replaced by a contents page |

## Figure

| Key | Size | Placement |
|---|---|---|
| `cover_01` | 1920×1080 | Article cover — ring toss (peg is fixed, ring moves) |
| `bg_01` | 1920×720 | Background behind hero (no figures) |
| `sc_01_outro` | 1200×800 | Outro — just two bars of different length on a chalkboard |
| `cover_01_thumb` | 600×400 | Contents thumbnail |
| `cover_01_og` | 1200×630 | Share preview |

All three images were made as 16-bit RPG pixel art. The pictures are placed as WebP in `assets/img/` (about 574 KB total) and referenced by relative path from the HTML — the HTML and the `assets/` folder must be moved together. If an image fails to load, a fallback box with a description appears in its place, so page functionality is unaffected. The 16 character expressions were extracted from the character pack and embedded in the HTML (96px, about 86 KB).

## Check log

| Item | Result |
|---|---|
| Console errors | 0 |
| External requests | One font (IBM Plex Sans KR) |
| Browser storage | Used: 0 |
| Data blocks | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` all parse successfully · 56 points · 66 relations · 0 broken relations · 0 isolated points |
| Package ZIP | Pass — 12 files, archive check clean |
| Image loading | Pass — all three images display correctly at 390 and 1280px |
| 390px horizontal overflow | Pass — in actual Chrome `scrollWidth === 390`, 0 overflowing elements (no overflow at 1280 or 768px either) |
| Persona review | Average of six people **4.33** / 5.0 (before changes 3.25 → 1st round 3.92 → 2nd round 4.33) |

## License

Please contact the author about the documents and code. **The names, settings, and illustrations of the characters (the Doctor, the assistant Haru, the Fruit Fly Researcher, and AbaBot) belong to the rights holder, Ahn Sangsun, and may not be used without permission.**

As of 2026-11-20

---

<a id="zh"></a>

# 卫生统计研究室 (health_stats_lab)

这是一套研究室解读仪表板系列，让非专业读者也能读完卫生统计内容。每一篇都是**无需外部库的单一 HTML 文件**，双击即可打开。

撰文 · 安尚善（[简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)） · (株)M-Robo 代表

## 语言

本系列提供韩文原版及 6 种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次进入韩文页面时，若浏览器语言受支持，则会切换到对应语言版本。通过译文地址进入则直接打开。
- 在地址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## 目录

| 编号 | 标题 | 领域 | 文件 |
|---|---|---|---|
| 01 | 新药凭什么数字获批 — 临床试验的统计与 AI | 统计学（主）· 人工智能（辅） | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.zh.html) |

## 第 01 篇结构

从临床前到上市后 4 期的各道关卡，以乘法结构看待；学习区分通过与淘汰的统计判定规则；再直接计算事件数少的小样本的均值。最后引入 AI，分辨哪些环节因此变得简单、哪些环节依然保持原样。

| 步骤 | 内容 | 可操作的模型 |
|---|---|---|
| ① | 新药开发与临床试验的全流程 | 关卡通过模型 — 候选在哪里减少 |
| ② | 临床中的统计假设检验，基于事件数的设计 | 判定模型 — 效应量与样本量 |
| ③ | 小样本、方差未知时的均值估计（t 分布 95% 置信区间） | 套圈模型 — 用同一方法重复估计 100 次 |
| ④ | 亚组陷阱与基线率，无标签探索 | 飞镖模型 · 排序地图模型 · 遮字复原模型 |
| ⑤ | 事先信息封存验证，AI 引入各阶段分析 | 封存评分模型 |

- 对决主题：“仅凭疫情初期信息能否提前指认逃逸变异？” → 结果 **C（有条件）**，判定保留
- 页面末尾附有可搜索的**知识索引**（56 个点·66 个关系）以及**本体·文献包**（12 个文件的 ZIP）

## 如何读数字

- 画面中的模拟实验数值均为**固定随机种子的说明用模型**，并非实际测量值。每个画布上都标有 `说明用模型 · 非真实数据` 标记。
- 仅从文献引用的数值带有脚注编号，页脚来源表中提供原文链接。
- ③步示例取自 Pagano·Gauvreau, *Principles of Biostatistics*（第 2 版，Duxbury, 2000）置信区间章节的 “Antacids and plasma aluminum level” 例题，单位 µg/L 也是原例题的单位。
- 参考文献共 12 条，其中二手资料仅 1 条，即企业案例资料（正文脚注中已注明）。其余为学术期刊论文、机构官方文章及教材。
- 本仓库资料仅供教育用途，不作为医学判断或投资判断的依据。

## 文件

| 文件 | 内容 |
|---|---|
| `01_clinical_stats_ai.html` | 第 01 篇正文（单一 HTML，外部请求仅字体一个） |
| `IMG_01_clinical_stats_ai.md` | 图像制作说明书 — 待新绘 3 张图的提示词与采用流程 |
| `COVER_01_clinical_stats_ai.md` | 文章封面指令（韩文指令 + 英文提示词 + 收到后检查清单） |
| `cover_manifest.json` | 封面·场景图、本体位置、译文语言现状 |
| `docs/REVIEW_01_personas.md` | 六位人物角色的审阅结果与修改记录 |
| `assets/img/` | 封面·背景·结尾图及缩略图与分享预览 |
| `index.html` | 临时指引 — 前往第 01 篇。第 2 篇发布后将替换为目录页 |

## 图

| 键 | 尺寸 | 位置 |
|---|---|---|
| `cover_01` | 1920×1080 | 文章封面 — 套圈（桩子固定，圈会移动） |
| `bg_01` | 1920×720 | 首屏背景（无人物） |
| `sc_01_outro` | 1200×800 | 结尾 — 黑板上仅有两根长度不同的棍 |
| `cover_01_thumb` | 600×400 | 目录缩略图 |
| `cover_01_og` | 1200×630 | 分享预览 |

三张图均以 16 位 RPG 像素画制作。图片以 WebP 格式（合计约 574 KB）存于 `assets/img/`，HTML 通过相对路径调用——HTML 与 `assets/` 文件夹须一同搬移。若图片无法加载，会显示带说明的替代框，不影响页面功能。角色的 16 种表情取自角色包，已内嵌于 HTML 中（96px，约 86 KB）。

## 检查记录

| 项目 | 结果 |
|---|---|
| 控制台错误 | 0 |
| 外部请求 | 字体（IBM Plex Sans KR）一个 |
| 浏览器存储 | 使用 0 |
| 数据块 | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` 全部解析通过 · 点 56·关系 66 · 断开的关系 0 · 孤立点 0 |
| 包 ZIP | 通过 — 12 个文件，压缩检查无异常 |
| 图片加载 | 通过 — 390·1280px 下三张图均正常显示 |
| 390px 横向溢出 | 通过 — 在实际 Chrome 中 `scrollWidth === 390`，溢出元素 0 个（1280·768px 也无溢出） |
| 角色评审 | 六人平均 **4.33** / 5.0（修改前 3.25 → 第一轮 3.92 → 第二轮 4.33） |

## 许可协议

文档与代码请咨询作者。**角色（博士·助手 Haru·果蝇研究员·算盘宝）的名称、设定与图像归版权人安尚善所有，未经许可不得使用。**

截至 2026-11-20

---

<a id="ja"></a>

# 保健統計研究室 (health_stats_lab)

保健統計を非専門の読者が最後まで読めるようにする研究室の解説ダッシュボードシリーズです。各編は**外部ライブラリのない単一HTMLファイル**で、ダブルクリックで直接開けます。

文 · アン・サンソン ([紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (株)M-Robo 代表

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## 目次

| 番号 | タイトル | 分野 | ファイル |
|---|---|---|---|
| 01 | 新薬はどんな数字で承認されるのか — 臨床試験の統計とAI | 統計学(主) · 人工知能(補助) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.ja.html) |

## 01編の構成

前臨床から承認後の第4相までの関門を掛け算の構造として見て、通過・脱落を分ける統計的判定規則を学び、分散の分からない小標本の平均を実際に計算してみます。最後にAIを入れると、どの部分が単純になり、どこがそのまま残るのかを見分けます。

| 段階 | 扱う内容 | 直接いじるモデル |
|---|---|---|
| ① | 新薬開発と臨床試験の全過程 | 関門通過モデル — 候補はどこで減るのか |
| ② | 臨床での統計的仮説検定、事例数に基づく設計 | 判定モデル — 効果サイズと標本数 |
| ③ | 分散の分からない小標本の平均推定 (t分布95%信頼区間) | 輪投げモデル — 同じ方法で100回推定 |
| ④ | 下位集団の罠・基礎比率、ラベルなしの探索 | ダーツモデル · 順序地図モデル · 隠された場所の復元モデル |
| ⑤ | 事前情報の封印検証、AI導入段階ごとの分析 | 封印採点モデル |

- 対決テーマ: 「パンデミック初期の情報だけで回避変異を先に指名できるか」→ 結果 **C(条件付き)**、判定保留
- ページ末尾に検索可能な**知識索引** (点56・関係66) と**オントロジー・書誌パッケージ** (12ファイルのZIP) を収録

## 数字を読む規則

- 画面のシミュレーション数値はすべて**シードを固定した説明用モデル**で、実際の測定値ではありません。キャンバスごとに `説明用モデル・実データではない` の表示が付いています。
- 文献から取った数値だけに脚注番号が付き、末尾の出典表に原文リンクがあります。
- ③段階の例はPagano・Gauvreau, *Principles of Biostatistics* 第2版(Duxbury, 2000)の信頼区間の章にある 'Antacids and plasma aluminum level' の例題で、単位µg/Lも原例題の単位です。
- 参考文献は12件で、二次資料は企業の事例資料1件だけです(脚注にそう書いています)。残りは学術誌の論文・機関の公式文書・教科書です。
- このリポジトリの資料は教育用で、医学的判断や投資判断の根拠ではありません。

## ファイル

| ファイル | 内容 |
|---|---|
| `01_clinical_stats_ai.html` | 01編本文 (単一HTML、外部リクエストはフォント1つ) |
| `IMG_01_clinical_stats_ai.md` | 画像制作仕様書 — 新たに描く絵3枚のプロンプトと反映手順 |
| `COVER_01_clinical_stats_ai.md` | 記事の表紙指示文 (韓国語の指示 + 英語プロンプト + 受け取った後の点検リスト) |
| `cover_manifest.json` | 表紙・場面の絵、オントロジーの位置、翻訳言語の状況 |
| `docs/REVIEW_01_personas.md` | ペルソナ6名の検収結果と反映記録 |
| `assets/img/` | 表紙・背景・アウトロの絵とサムネイル・共有プレビュー |
| `index.html` | 仮の案内 — 01編へ移動。2編ができたら目次ページに置き換えます |

## 図

| キー | サイズ | 位置 |
|---|---|---|
| `cover_01` | 1920×1080 | 記事の表紙 — 輪投げ(杭は固定、輪が動く) |
| `bg_01` | 1920×720 | ヒーローの後ろの背景 (人物なし) |
| `sc_01_outro` | 1200×800 | アウトロ — 黒板に長さの違う棒が2本あるだけ |
| `cover_01_thumb` | 600×400 | 目次のサムネイル |
| `cover_01_og` | 1200×630 | 共有プレビュー |

3枚とも16ビットRPGのドット絵で制作しました。絵は `assets/img/` にWebP(合計約574 KB)で置き、HTMLから相対パスで呼び出しています — HTMLと `assets/` フォルダは一緒に移動する必要があります。絵が読み込めない場合は説明入りの代替ボックスが代わりに表示されるので、ページの機能には影響しません。キャラクターの表情16種はキャラクターパックから抜き出し、HTMLに埋め込みました(96px、約86 KB)。

## 点検記録

| 項目 | 結果 |
|---|---|
| コンソールエラー | 0 |
| 外部リクエスト | フォント(IBM Plex Sans KR) 1つ |
| ブラウザ保存領域 | 使用 0 |
| データブロック | `kg-raw`・`kg-ld`・`refs-csl`・`page-meta` すべて解析OK · 点56・関係66 · 途切れた関係0 · 孤立点0 |
| パッケージZIP | 合格 — 12ファイル、圧縮検査に異常なし |
| 絵の読み込み | 合格 — 390・1280pxで3枚とも正常に表示 |
| 390pxで横あふれ | 合格 — 実際のChromeで `scrollWidth === 390`、あふれる要素0個 (1280・768pxでもあふれなし) |
| ペルソナ評価 | 6名の平均 **4.33** / 5.0 (反映前 3.25 → 1次 3.92 → 2次 4.33) |

## ライセンス

文書とコードは著者にお問い合わせください。**キャラクター(博士・助手ハル・ショウジョウバエ研究員・アバボット)の名前・設定・絵は著作権者のアン・サンソンに帰属し、許可なく使用できません。**

基準時点 2026-11-20

---

<a id="uz"></a>

# Sogʻliqni saqlash statistikasi laboratoriyasi (health_stats_lab)

Sogʻliqni saqlash statistikasini mutaxassis boʻlmagan oʻquvchi oxirigacha oʻqiy oladigan qilib yaratilgan tadqiqot laboratoriyasi sharhlar paneli seriyasi. Har bir qism **tashqi kutubxonasiz yagona HTML fayl** boʻlib, ikki marta bosish bilan ochiladi.

Muallif: Ahn Sangsun ([tanishtiruv](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · M-Robo kompaniyasi rahbari

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi variantda koʻriladi.

- Tanlash: sahifa tepasidagi menyudagi 🌐 til tanlagichida yoki pastki oʻng burchakdagi 🌐 bannerda tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganingizda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtadi. Tarjima manziliga kirsangiz, shu holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Til fayli `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Mundarija

| Raqam | Sarlavha | Soha | Fayllar |
|---|---|---|---|
| 01 | Yangi dori qanday raqamlar bilan ruxsat oladi — klinik sinovlarning statistikasi va sun'iy intellekt | Statistika (asosiy) · sun'iy intellekt (yordamchi) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.uz.html) |

## 01-qism tarkibi

Preklinikadan 4-bosqich klinik kuzatuvgacha boʻlgan toʻsiqlarni koʻpaytirish tuzilmasi sifatida koʻrib chiqamiz, oʻtish va rad etishni ajratadigan statistik qaror qoidasini oʻrganamiz, keyin dispersiyasi nomaʼlum kichik namuna oʻrtachasini oʻzimiz hisoblaymiz. Oxirida sun'iy intellekt qoʻshilganda qaysi bosqich soddalashadi va qaysi biri oʻzgarmay qolishini ajratamiz.

| Bosqich | Nima qilamiz | Qoʻlda sinaladigan model |
|---|---|---|
| ① | Dori ishlab chiqish va klinik sinovlarning butun jarayoni | Toʻsiqdan oʻtish modeli — nomzodlar qayerda kamayadi |
| ② | Klinikada statistik gipoteza sinovi, voqealar soniga asoslangan loyiha | Qaror modeli — effekt kattaligi va namuna soni |
| ③ | Dispersiyasi nomaʼlum kichik namunada oʻrtacha bahosi (t taqsimot, 95% ishonch oraligʻi) | Halqa tashlash modeli — xuddi shu usul bilan 100 marta baholash |
| ④ | Kichik guruh tuzogʻi va asos foizi, belgisiz qidiruv | Nishon modeli · tartib xaritasi modeli · niqoblangan harfni tiklash modeli |
| ⑤ | Oldindan maʼlumotni muhrlangan tekshirish, sun'iy intellekt joriy etish bosqichlarini tahlil qilish | Muhrlangan baholash modeli |

- Bellashuv mavzusi: “Pandemiyaning dastlabki maʼlumoti bilan qochuvchi mutatsiyani oldindan nomlash mumkinmi” → natija **C (shartli)**, hukm kechiktirildi
- Sahifa oxirida qidiriladigan **bilimlar indeksi** (56 nuqta, 66 bogʻlanish) va **ontologiya va bibliografiya toʻplami** (12 fayldan iborat ZIP) mavjud

## Raqamlarni oʻqish qoidasi

- Ekrandagi simulyatsiya raqamlari barchasi **tasodifiy urugʻi qotirilgan tushuntirish modellari** boʻlib, haqiqiy oʻlchov natijalari emas. Har bir kanvada `Tushuntirish modeli · haqiqiy maʼlumot emas` belgisi bor.
- Faqat adabiyotdan olingan raqamlarga izoh raqami qoʻyilgan, pastki manbalar jadvalida asl havolalar bor.
- ③-bosqich misoli Pagano·Gauvreau, *Principles of Biostatistics* 2-nashri (Duxbury, 2000) ishonch oraligʻi bobidagi ‘Antacids and plasma aluminum level’ namunasi, µg/L birligi ham asl namunadagidek.
- Adabiyotlar roʻyxati 12 ta, ikkilamchi manba faqat 1 ta kompaniya keys maʼlumoti (izohda shunday yozilgan). Qolganlari ilmiy jurnal maqolalari, tashkilotlarning rasmiy matnlari va darsliklar.
- Bu omborning maʼlumotlari taʼlim uchun boʻlib, tibbiy yoki investitsion qarorlar uchun asos emas.

## Fayllar

| Fayllar | Mazmun |
|---|---|
| `01_clinical_stats_ai.html` | 01-qism asosiy matni (yagona HTML, tashqi soʻrov — bitta shrift) |
| `IMG_01_clinical_stats_ai.md` | Rasm ishlab chiqarish spetsifikatsiyasi — yangi chiziladigan 3 rasm uchun prompt va joriy etish tartibi |
| `COVER_01_clinical_stats_ai.md` | Maqola muqovasi koʻrsatmasi (koreyscha koʻrsatma + inglizcha prompt + olingandan keyingi tekshiruv roʻyxati) |
| `cover_manifest.json` | Muqova va sahna rasmlari, ontologiyadagi oʻrni, tarjima tillari holati |
| `docs/REVIEW_01_personas.md` | Olti persona tekshiruvi natijalari va joriy etish yozuvi |
| `assets/img/` | Muqova, fon va xulosa rasmlari hamda kichik rasm va ulashish oldindan koʻrinishi |
| `index.html` | Vaqtinchalik xabar — 01-qismga oʻting. 2-qism chiqqanda mundarija sahifasi bilan almashtiriladi |

## Rasm

| Kalit | Oʻlcham | Joy |
|---|---|---|
| `cover_01` | 1920×1080 | Maqola muqovasi — halqa tashlash (qoziq qotirilgan, halqa harakatlanadi) |
| `bg_01` | 1920×720 | Hero ortidagi fon (odam yoʻq) |
| `sc_01_outro` | 1200×800 | Xulosa — doskada uzunligi turli 2 ta chiziq xolos |
| `cover_01_thumb` | 600×400 | Mundarija kichik rasmi |
| `cover_01_og` | 1200×630 | Ulashish oldindan koʻrinishi |

Uchala rasm 16-bit RPG piksel-artda ishlangan. Rasmlar `assets/img/` ichida WebP (jami taxminan 574 KB) holda saqlanadi va HTMLda nisbiy yoʻl bilan chaqiriladi — HTML va `assets/` papkasi birga koʻchirilishi kerak. Rasm yuklanmasa, oʻrniga tavsifli oʻrin koʻrinadi, sahifa ishlashiga taʼsir qilmaydi. Qahramon mimikasining 16 varianti personajlar paketidan olinib HTML ichiga joylashtirilgan (96px, taxminan 86 KB).

## Tekshiruv yozuvi

| Band | Natija |
|---|---|
| Konsol xatolari | 0 |
| Tashqi soʻrovlar | Shrift (IBM Plex Sans KR) bitta |
| Brauzer xotirasi | Foydalanilmaydi (0) |
| Maʼlumot bloklari | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` barchasi parsing oʻtdi · nuqta 56·bogʻlanish 66 · uzilgan bogʻlanish 0 · yakka nuqta 0 |
| ZIP toʻplam | Oʻtdi — 12 fayl, arxiv tekshiruvida xato yoʻq |
| Rasmlarni yuklash | Oʻtdi — 390 va 1280px da uchala rasm ham toʻgʻri koʻrinadi |
| 390px da gorizontal chiqib ketish | Oʻtdi — haqiqiy Chrome da `scrollWidth === 390`, chiqib ketgan element 0 ta (1280 va 768px da ham chiqish yoʻq) |
| Persona bahosi | Olti kishi oʻrtachasi **4.33** / 5.0 (tuzatishdan oldin 3.25 → 1-tur 3.92 → 2-tur 4.33) |

## Litsenziya

Hujjat va kod uchun muallifga murojaat qiling. **Personajlar (doktor, yordamchi Haru, drosophila tadqiqotchisi, AbaBot) nomi, sozlamasi va rasmlari muallif Ahn Sangsunga tegishli va ruxsatsiz ishlatilishi mumkin emas.**

Hisob sanasi 2026-11-20

---

<a id="ru"></a>

# Лаборатория статистики здоровья (health_stats_lab)

Серия исследовательских панелей объяснений, которая помогает читателю без специальной подготовки дочитать статистику здоровья до конца. Каждый выпуск — **один HTML-файл без внешних библиотек**, открывается двойным щелчком.

Текст · Ан Сансун ([о себе](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · генеральный директор M-Robo

## Язык

Эта серия доступна на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 языка или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом заходе на корейскую страницу, если язык браузера поддерживается, страница перейдёт на соответствующую языковую версию. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы открыть сразу на нужном языке, добавьте к адресу что-то вроде `?lang=en`.
- Имя языкового файла имеет вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Оглавление

| Номер | Название | Область | Файлы |
|---|---|---|---|
| 01 | Какими числами одобряют новый препарат — статистика клинических испытаний и ИИ | Статистика (основа) · искусственный интеллект (вспомогательно) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.ru.html) |

## Состав выпуска 01

Рассматриваем этапы от доклинических исследований до постмаркетингового наблюдения фазы 4 как произведение вероятностей, изучаем статистические правила, по которым решается прохождение и отсев, затем сами вычисляем среднее по малой выборке с неизвестной дисперсией. В конце добавляем ИИ и выясняем, на каких этапах он упрощает работу, а где ничего не меняется.

| Этап | Что разбираем | Модель, с которой можно работать |
|---|---|---|
| ① | Весь путь разработки лекарства и клинических испытаний | Модель прохождения барьеров — где отсеиваются кандидаты |
| ② | Статистическая проверка гипотез в клинике, планирование по числу событий | Модель решения — размер эффекта и размер выборки |
| ③ | Оценка среднего по малой выборке с неизвестной дисперсией (95% доверительный интервал по t-распределению) | Модель бросания колец — 100 оценок тем же методом |
| ④ | Ловушки подгрупп, базовый уровень, поиск без меток | Модель дартса · модель карты порядка · модель восстановления закрытого символа |
| ⑤ | Проверка с запечатанной предварительной информацией, анализ по этапам внедрения ИИ | Модель запечатанной оценки |

- Тема поединка: «Можно ли по начальной информации пандемии заранее указать вариант, уходящий от иммунитета» → итог **C (условно)**, вердикт отложен
- В конце страницы: ищущийся **указатель знаний** (56 точек, 66 связей) и **пакет онтологии и библиографии** (ZIP из 12 файлов)

## Правила чтения чисел

- Все числа модельных экспериментов на экране — **объяснительная модель с фиксированным seed**, а не реальные измерения. На каждом холсте стоит метка `Учебная модель · не реальные данные`.
- Снабжены сносками номера только числа, взятые из литературы; в таблице источников внизу есть ссылки на оригиналы.
- Пример шага ③ — «Antacids and plasma aluminum level» из главы о доверительных интервалах в Pagano и Gauvreau, *Principles of Biostatistics*, 2-е изд. (Duxbury, 2000); единица µg/L тоже из исходного примера.
- В списке 12 источников, из них только 1 вторичный — кейс-материал компании (в сноске так и указано). Остальное — научные статьи, официальные тексты учреждений и учебники.
- Материалы этого репозитория предназначены для обучения и не являются основанием для медицинских или инвестиционных решений.

## Файлы

| Файлы | Содержание |
|---|---|
| `01_clinical_stats_ai.html` | Текст выпуска 01 (один HTML, внешний запрос только для одного шрифта) |
| `IMG_01_clinical_stats_ai.md` | Спецификация иллюстраций — промпты трёх новых рисунков и порядок внедрения |
| `COVER_01_clinical_stats_ai.md` | Инструкция для обложки статьи (инструкция на корейском + промпт на английском + список проверки после получения) |
| `cover_manifest.json` | Обложка и сценические иллюстрации, положение в онтологии, состояние переводов |
| `docs/REVIEW_01_personas.md` | Результаты проверки шестью персонажами и журнал внесённых правок |
| `assets/img/` | Иллюстрации для обложки, фона и концовки, миниатюры и превью для публикации |
| `index.html` | Временная подсказка — переход к выпуску 01. Когда появится выпуск 2, страница оглавления заменит её |

## Рисунок

| Ключ | Размер | Место |
|---|---|---|
| `cover_01` | 1920×1080 | Обложка статьи — бросание колец (колышек неподвижен, кольцо двигается) |
| `bg_01` | 1920×720 | Фон за героем (без людей) |
| `sc_01_outro` | 1200×800 | Концовка — на доске только две палочки разной длины |
| `cover_01_thumb` | 600×400 | Миниатюра в оглавлении |
| `cover_01_og` | 1200×630 | Превью для публикации |

Все три рисунка выполнены в пиксель-арте 16-бит RPG. Рисунки лежат в `assets/img/` в формате WebP (всего около 574 KB), и HTML подгружает их по относительному пути — HTML и папку `assets/` нужно переносить вместе. Если рисунок не загрузился, вместо него появляется блок с описанием, на работу страницы это не влияет. 16 выражений персонажей взяты из набора персонажей и встроены в HTML (96px, около 86 KB).

## Журнал проверок

| Пункт | Результат |
|---|---|
| Ошибки консоли | 0 |
| Внешние запросы | Один шрифт (IBM Plex Sans KR) |
| Хранилище браузера | Не используется (0) |
| Блоки данных | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` все разбираются · 56 точек, 66 связей · разорванных связей 0 · изолированных точек 0 |
| ZIP пакета | Пройдено — 12 файлов, ошибок сжатия нет |
| Загрузка рисунков | Пройдено — все три рисунка отображаются корректно при 390 и 1280px |
| Горизонтальный выход за 390px | Пройдено — в реальном Chrome `scrollWidth === 390`, элементов за пределами 0 (при 1280 и 768px тоже без выхода) |
| Оценка персонажами | Среднее по шести персонажам **4.33** / 5.0 (до правок 3.25 → 1-я правка 3.92 → 2-я правка 4.33) |

## Лицензия

По документам и коду обращайтесь к автору. **Имена, описания и изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот) принадлежат автору Ан Сансуну и не могут использоваться без разрешения.**

Состояние на 2026-11-20

---

<a id="vi"></a>

# Phòng thí nghiệm Thống kê y tế (health_stats_lab)

Đây là loạt bảng điều khiển giải thích của phòng thí nghiệm nhằm giúp người không chuyên đọc hết thống kê y tế. Mỗi phần là **một tệp HTML đơn không cần thư viện ngoài**, nhấp đúp là mở được ngay.

Viết bởi Ahn Sangsun ([giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · Giám đốc điều hành M-Robo

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: dùng ô 🌐 chọn ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Mục lục

| Số | Tiêu đề | Lĩnh vực | Tệp |
|---|---|---|---|
| 01 | Thuốc mới được phê duyệt bằng những con số nào — thống kê thử nghiệm lâm sàng và AI | Thống kê học (chính) · Trí tuệ nhân tạo (hỗ trợ) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.vi.html) |

## Cấu trúc tập 01

Xem các cửa ải từ tiền lâm sàng đến pha 4 sau phê duyệt như một cấu trúc nhân, học các quy tắc phán định thống kê để đạt hay trượt, rồi tự tính trung bình của mẫu nhỏ khi chưa biết phương sai. Cuối cùng, khi đưa AI vào, ta xác định được chỗ nào trở nên đơn giản và chỗ nào vẫn giữ nguyên.

| Giai đoạn | Đối tượng | Mô hình có thể thao tác trực tiếp |
|---|---|---|
| ① | Toàn bộ quy trình phát triển thuốc và thử nghiệm lâm sàng | Mô hình qua cửa — ứng viên giảm ở đâu |
| ② | Kiểm định giả thuyết thống kê trong lâm sàng, thiết kế dựa trên số sự kiện | Mô hình phán định — kích thước hiệu quả và cỡ mẫu |
| ③ | Ước lượng trung bình mẫu nhỏ khi chưa biết phương sai (khoảng tin cậy 95% theo phân phối t) | Mô hình ném vòng — ước lượng 100 lần theo cùng một cách |
| ④ | Bẫy nhóm con, tỷ lệ nền, tìm kiếm không nhãn | Mô hình phi tiêu · mô hình bản đồ trình tự · mô hình khôi phục vị trí bị che |
| ⑤ | Kiểm chứng bịt kín thông tin trước, phân tích từng giai đoạn khi đưa AI vào | Mô hình chấm điểm niêm phong |

- Chủ đề đối đầu: “Có thể nhận diện trước biến thể né tránh chỉ từ thông tin giai đoạn đầu đại dịch không” → kết quả **C (có điều kiện)**, hoãn phán định
- Cuối trang có **chỉ mục tri thức** (56 điểm · 66 quan hệ) có thể tìm kiếm và **gói bản thể học · thư mục** (ZIP 12 tệp)

## Quy tắc đọc số liệu

- Mọi số liệu mô phỏng trên màn hình đều là **mô hình minh họa với seed cố định**, không phải giá trị đo thật. Mỗi canvas đều có nhãn `mô hình minh họa · không phải dữ liệu thật`.
- Chỉ những số lấy từ tài liệu mới có số chú thích, và bảng nguồn ở chân trang có liên kết nguyên văn.
- Ví dụ bước ③ là ví dụ “Antacids and plasma aluminum level” trong chương khoảng tin cậy của Pagano·Gauvreau, *Principles of Biostatistics* ấn bản 2 (Duxbury, 2000), và đơn vị µg/L cũng là đơn vị của ví dụ gốc.
- Tài liệu tham khảo gồm 12 mục, trong đó nguồn thứ cấp chỉ có 1 mục là tài liệu tình huống doanh nghiệp (đã ghi rõ trong chú thích). Phần còn lại là bài báo học thuật, bài công bố chính thức của tổ chức, và giáo trình.
- Tài liệu trong kho này chỉ phục vụ giáo dục và không phải căn cứ cho phán đoán y khoa hay đầu tư.

## Tệp

| Tệp | Nội dung |
|---|---|
| `01_clinical_stats_ai.html` | Tập 01 nội dung (HTML đơn, chỉ một yêu cầu bên ngoài là phông chữ) |
| `IMG_01_clinical_stats_ai.md` | Đặc tả sản xuất hình ảnh — prompt của 3 hình mới cần vẽ và quy trình áp dụng |
| `COVER_01_clinical_stats_ai.md` | Chỉ dẫn ảnh bìa bài (chỉ dẫn tiếng Hàn + prompt tiếng Anh + danh sách kiểm tra sau khi nhận) |
| `cover_manifest.json` | Hình bìa và cảnh, vị trí trong ontology, tình trạng ngôn ngữ bản dịch |
| `docs/REVIEW_01_personas.md` | Kết quả thẩm định của sáu persona và nhật ký áp dụng |
| `assets/img/` | Hình bìa, nền và outro cùng ảnh thu nhỏ và xem trước khi chia sẻ |
| `index.html` | Thông báo tạm — chuyển sang tập 01. Khi có tập 2 sẽ thay bằng trang mục lục |

## Hình

| Khóa | Kích thước | Vị trí |
|---|---|---|
| `cover_01` | 1920×1080 | Ảnh bìa bài — ném vòng (cọc cố định, vòng di chuyển) |
| `bg_01` | 1920×720 | Nền sau hero (không có nhân vật) |
| `sc_01_outro` | 1200×800 | Outro — trên bảng chỉ có hai thanh dài khác nhau |
| `cover_01_thumb` | 600×400 | Ảnh thu nhỏ mục lục |
| `cover_01_og` | 1200×630 | Xem trước khi chia sẻ |

Cả ba hình đều được làm theo phong cách pixel art RPG 16-bit. Hình được đặt ở `assets/img/` dạng WebP (tổng khoảng 574 KB) và HTML gọi bằng đường dẫn tương đối — phải chuyển cả HTML và thư mục `assets/` cùng nhau. Nếu không tải được hình, một khung thay thế có mô tả sẽ hiện ra nên chức năng trang không bị ảnh hưởng. 16 biểu cảm nhân vật được lấy từ bộ nhân vật và nhúng sẵn trong HTML (96px, khoảng 86 KB).

## Ghi chép kiểm tra

| Hạng mục | Kết quả |
|---|---|
| Lỗi console | 0 |
| Yêu cầu bên ngoài | Một phông chữ (IBM Plex Sans KR) |
| Kho lưu trữ trình duyệt | Dùng 0 |
| Khối dữ liệu | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` đều phân tích cú pháp thành công · 56 điểm·66 quan hệ · đứt quan hệ 0 · điểm cô lập 0 |
| Gói ZIP | Đạt — 12 tệp, kiểm tra nén không có lỗi |
| Tải hình | Đạt — cả ba hình hiển thị bình thường ở 390·1280px |
| Tràn ngang 390px | Đạt — trên Chrome thực tế `scrollWidth === 390`, 0 phần tử bị tràn (cũng không tràn ở 1280·768px) |
| Đánh giá persona | Trung bình sáu người **4.33** / 5.0 (trước khi áp dụng 3.25 → lần 1 3.92 → lần 2 4.33) |

## Giấy phép

Về tài liệu và mã nguồn, vui lòng liên hệ tác giả. **Tên, thiết lập và hình của nhân vật (Tiến sĩ·trợ lý Haru·Nhà nghiên cứu Ruồi giấm·AbaBot) thuộc về tác giả Ahn Sangsun và không được sử dụng khi chưa có sự cho phép.**

Thời điểm chuẩn 2026-11-20

---

<a id="vi"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Phòng thí nghiệm Thống kê y tế (health_stats_lab)

Đây là loạt bảng điều khiển giải thích của phòng thí nghiệm nhằm giúp người không chuyên đọc hết thống kê y tế. Mỗi phần là **một tệp HTML đơn không cần thư viện ngoài**, nhấp đúp là mở được ngay.

Viết bởi Ahn Sangsun ([giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · Giám đốc điều hành M-Robo

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: dùng ô 🌐 chọn ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Mục lục

| Số | Tiêu đề | Lĩnh vực | Tệp |
|---|---|---|---|
| 01 | Thuốc mới được phê duyệt bằng những con số nào — thống kê thử nghiệm lâm sàng và AI | Thống kê học (chính) · Trí tuệ nhân tạo (hỗ trợ) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.vi.html) |

## Cấu trúc tập 01

Xem các cửa ải từ tiền lâm sàng đến pha 4 sau phê duyệt như một cấu trúc nhân, học các quy tắc phán định thống kê để đạt hay trượt, rồi tự tính trung bình của mẫu nhỏ khi chưa biết phương sai. Cuối cùng, khi đưa AI vào, ta xác định được chỗ nào trở nên đơn giản và chỗ nào vẫn giữ nguyên.

| Giai đoạn | Đối tượng | Mô hình có thể thao tác trực tiếp |
|---|---|---|
| ① | Toàn bộ quy trình phát triển thuốc và thử nghiệm lâm sàng | Mô hình qua cửa — ứng viên giảm ở đâu |
| ② | Kiểm định giả thuyết thống kê trong lâm sàng, thiết kế dựa trên số sự kiện | Mô hình phán định — kích thước hiệu quả và cỡ mẫu |
| ③ | Ước lượng trung bình mẫu nhỏ khi chưa biết phương sai (khoảng tin cậy 95% theo phân phối t) | Mô hình ném vòng — ước lượng 100 lần theo cùng một cách |
| ④ | Bẫy nhóm con, tỷ lệ nền, tìm kiếm không nhãn | Mô hình phi tiêu · mô hình bản đồ trình tự · mô hình khôi phục vị trí bị che |
| ⑤ | Kiểm chứng bịt kín thông tin trước, phân tích từng giai đoạn khi đưa AI vào | Mô hình chấm điểm niêm phong |

- Chủ đề đối đầu: “Có thể nhận diện trước biến thể né tránh chỉ từ thông tin giai đoạn đầu đại dịch không” → kết quả **C (có điều kiện)**, hoãn phán định
- Cuối trang có **chỉ mục tri thức** (56 điểm · 66 quan hệ) có thể tìm kiếm và **gói bản thể học · thư mục** (ZIP 12 tệp)

## Quy tắc đọc số liệu

- Mọi số liệu mô phỏng trên màn hình đều là **mô hình minh họa với seed cố định**, không phải giá trị đo thật. Mỗi canvas đều có nhãn `mô hình minh họa · không phải dữ liệu thật`.
- Chỉ những số lấy từ tài liệu mới có số chú thích, và bảng nguồn ở chân trang có liên kết nguyên văn.
- Ví dụ bước ③ là ví dụ “Antacids and plasma aluminum level” trong chương khoảng tin cậy của Pagano·Gauvreau, *Principles of Biostatistics* ấn bản 2 (Duxbury, 2000), và đơn vị µg/L cũng là đơn vị của ví dụ gốc.
- Tài liệu tham khảo gồm 12 mục, trong đó nguồn thứ cấp chỉ có 1 mục là tài liệu tình huống doanh nghiệp (đã ghi rõ trong chú thích). Phần còn lại là bài báo học thuật, bài công bố chính thức của tổ chức, và giáo trình.
- Tài liệu trong kho này chỉ phục vụ giáo dục và không phải căn cứ cho phán đoán y khoa hay đầu tư.

## Tệp

| Tệp | Nội dung |
|---|---|
| `01_clinical_stats_ai.html` | Tập 01 nội dung (HTML đơn, chỉ một yêu cầu bên ngoài là phông chữ) |
| `IMG_01_clinical_stats_ai.md` | Đặc tả sản xuất hình ảnh — prompt của 3 hình mới cần vẽ và quy trình áp dụng |
| `COVER_01_clinical_stats_ai.md` | Chỉ dẫn ảnh bìa bài (chỉ dẫn tiếng Hàn + prompt tiếng Anh + danh sách kiểm tra sau khi nhận) |
| `cover_manifest.json` | Hình bìa và cảnh, vị trí trong ontology, tình trạng ngôn ngữ bản dịch |
| `docs/REVIEW_01_personas.md` | Kết quả thẩm định của sáu persona và nhật ký áp dụng |
| `assets/img/` | Hình bìa, nền và outro cùng ảnh thu nhỏ và xem trước khi chia sẻ |
| `index.html` | Thông báo tạm — chuyển sang tập 01. Khi có tập 2 sẽ thay bằng trang mục lục |

## Hình

| Khóa | Kích thước | Vị trí |
|---|---|---|
| `cover_01` | 1920×1080 | Ảnh bìa bài — ném vòng (cọc cố định, vòng di chuyển) |
| `bg_01` | 1920×720 | Nền sau hero (không có nhân vật) |
| `sc_01_outro` | 1200×800 | Outro — trên bảng chỉ có hai thanh dài khác nhau |
| `cover_01_thumb` | 600×400 | Ảnh thu nhỏ mục lục |
| `cover_01_og` | 1200×630 | Xem trước khi chia sẻ |

Cả ba hình đều được làm theo phong cách pixel art RPG 16-bit. Hình được đặt ở `assets/img/` dạng WebP (tổng khoảng 574 KB) và HTML gọi bằng đường dẫn tương đối — phải chuyển cả HTML và thư mục `assets/` cùng nhau. Nếu không tải được hình, một khung thay thế có mô tả sẽ hiện ra nên chức năng trang không bị ảnh hưởng. 16 biểu cảm nhân vật được lấy từ bộ nhân vật và nhúng sẵn trong HTML (96px, khoảng 86 KB).

## Ghi chép kiểm tra

| Hạng mục | Kết quả |
|---|---|
| Lỗi console | 0 |
| Yêu cầu bên ngoài | Một phông chữ (IBM Plex Sans KR) |
| Kho lưu trữ trình duyệt | Dùng 0 |
| Khối dữ liệu | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` đều phân tích cú pháp thành công · 56 điểm·66 quan hệ · đứt quan hệ 0 · điểm cô lập 0 |
| Gói ZIP | Đạt — 12 tệp, kiểm tra nén không có lỗi |
| Tải hình | Đạt — cả ba hình hiển thị bình thường ở 390·1280px |
| Tràn ngang 390px | Đạt — trên Chrome thực tế `scrollWidth === 390`, 0 phần tử bị tràn (cũng không tràn ở 1280·768px) |
| Đánh giá persona | Trung bình sáu người **4.33** / 5.0 (trước khi áp dụng 3.25 → lần 1 3.92 → lần 2 4.33) |

## Giấy phép

Về tài liệu và mã nguồn, vui lòng liên hệ tác giả. **Tên, thiết lập và hình của nhân vật (Tiến sĩ·trợ lý Haru·Nhà nghiên cứu Ruồi giấm·AbaBot) thuộc về tác giả Ahn Sangsun và không được sử dụng khi chưa có sự cho phép.**

Thời điểm chuẩn 2026-11-20

---

<a id="en"></a>

# Health Statistics Lab (health_stats_lab)

This is a series of lab commentary dashboards that make health statistics readable to non-specialists from start to finish. Each installment is a **single HTML file with no external libraries**, and opens with a double-click.

Written by Ahn Sangsun ([About](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · CEO, M-Robo Inc.

## Language

This series is available in the original Korean and in six translations.

- To choose: pick from the 🌐 language selector at the top of the page, or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, you are moved to that language version. If you arrive via a translated URL, it opens as-is.
- Append `?lang=en` (or similar) to the URL to open directly in that language.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Open](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Contents

| No. | Title | Field | Files |
|---|---|---|---|
| 01 | Does a new drug get approved by which numbers? — Statistics and AI in clinical trials | Statistics (lead) · Artificial intelligence (support) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.en.html) |

## Installment 01 contents

From preclinical work through post-marketing Phase 4, we treat the hurdles as a multiplication structure, learn the statistical decision rules that separate pass from fail, then compute by hand the mean of a small sample with unknown variance. Finally, when AI is added, we identify which steps become simpler and which remain unchanged.

| Stage | What it covers | Interactive model |
|---|---|---|
| ① | The whole process of drug development and clinical trials | Gate-passing model — where do candidates get reduced? |
| ② | Statistical hypothesis testing in clinical settings; design based on the number of events | Decision model — effect size and sample size |
| ③ | Estimating the mean of a small sample with unknown variance (t-distribution 95% confidence interval) | Ring-toss model — estimating 100 times with the same method |
| ④ | Subgroup traps, base rates, exploration without labels | Dart model · ranking map model · masked-position reconstruction model |
| ⑤ | Sealed verification of prior information; step-by-step analysis of AI adoption | Sealed scoring model |

- Showdown topic: "Can one pick out evasive variants early using only information from the start of a pandemic?" → Result **C (conditional)**, verdict withheld
- At the end of the page: a searchable **knowledge index** (56 points, 66 relations) and an **ontology & bibliography package** (ZIP of 12 files)

## How to read the numbers

- All simulation figures on screen are **illustrative models with fixed seeds**, not actual measurements. Each canvas is labeled `Illustrative model · not real data`.
- Only figures taken from the literature carry footnote numbers, and the source table in the footer links to the originals.
- The step ③ example is the "Antacids and plasma aluminum level" example from the confidence-interval chapter of Pagano & Gauvreau, *Principles of Biostatistics* (2nd ed., Duxbury, 2000); the unit µg/L is also the original example's unit.
- There are 12 references; only one is secondary material — a corporate case study (noted as such in the footnotes). The rest are journal articles, official institutional publications, and textbooks.
- The materials in this repository are for education and are not a basis for medical or investment decisions.

## Files

| Files | Content |
|---|---|
| `01_clinical_stats_ai.html` | Installment 01 body (single HTML; one external request for a font) |
| `IMG_01_clinical_stats_ai.md` | Image production spec — prompts for the three new illustrations and the integration steps |
| `COVER_01_clinical_stats_ai.md` | Cover prompt for the article (Korean instructions + English prompt + checklist after receiving) |
| `cover_manifest.json` | Cover and scene illustrations, ontology placement, translation language status |
| `docs/REVIEW_01_personas.md` | Review results and change log from six personas |
| `assets/img/` | Illustrations for cover, background, and outro, plus thumbnail and share preview |
| `index.html` | Temporary notice — go to installment 01. When installment 2 exists, this will be replaced by a contents page |

## Figure

| Key | Size | Placement |
|---|---|---|
| `cover_01` | 1920×1080 | Article cover — ring toss (peg is fixed, ring moves) |
| `bg_01` | 1920×720 | Background behind hero (no figures) |
| `sc_01_outro` | 1200×800 | Outro — just two bars of different length on a chalkboard |
| `cover_01_thumb` | 600×400 | Contents thumbnail |
| `cover_01_og` | 1200×630 | Share preview |

All three images were made as 16-bit RPG pixel art. The pictures are placed as WebP in `assets/img/` (about 574 KB total) and referenced by relative path from the HTML — the HTML and the `assets/` folder must be moved together. If an image fails to load, a fallback box with a description appears in its place, so page functionality is unaffected. The 16 character expressions were extracted from the character pack and embedded in the HTML (96px, about 86 KB).

## Check log

| Item | Result |
|---|---|
| Console errors | 0 |
| External requests | One font (IBM Plex Sans KR) |
| Browser storage | Used: 0 |
| Data blocks | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` all parse successfully · 56 points · 66 relations · 0 broken relations · 0 isolated points |
| Package ZIP | Pass — 12 files, archive check clean |
| Image loading | Pass — all three images display correctly at 390 and 1280px |
| 390px horizontal overflow | Pass — in actual Chrome `scrollWidth === 390`, 0 overflowing elements (no overflow at 1280 or 768px either) |
| Persona review | Average of six people **4.33** / 5.0 (before changes 3.25 → 1st round 3.92 → 2nd round 4.33) |

## License

Please contact the author about the documents and code. **The names, settings, and illustrations of the characters (the Doctor, the assistant Haru, the Fruit Fly Researcher, and AbaBot) belong to the rights holder, Ahn Sangsun, and may not be used without permission.**

As of 2026-11-20

---

<a id="zh"></a>

# 卫生统计研究室 (health_stats_lab)

这是一套研究室解读仪表板系列，让非专业读者也能读完卫生统计内容。每一篇都是**无需外部库的单一 HTML 文件**，双击即可打开。

撰文 · 安尚善（[简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)） · (株)M-Robo 代表

## 语言

本系列提供韩文原版及 6 种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次进入韩文页面时，若浏览器语言受支持，则会切换到对应语言版本。通过译文地址进入则直接打开。
- 在地址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [直接查看](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## 目录

| 编号 | 标题 | 领域 | 文件 |
|---|---|---|---|
| 01 | 新药凭什么数字获批 — 临床试验的统计与 AI | 统计学（主）· 人工智能（辅） | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.zh.html) |

## 第 01 篇结构

从临床前到上市后 4 期的各道关卡，以乘法结构看待；学习区分通过与淘汰的统计判定规则；再直接计算事件数少的小样本的均值。最后引入 AI，分辨哪些环节因此变得简单、哪些环节依然保持原样。

| 步骤 | 内容 | 可操作的模型 |
|---|---|---|
| ① | 新药开发与临床试验的全流程 | 关卡通过模型 — 候选在哪里减少 |
| ② | 临床中的统计假设检验，基于事件数的设计 | 判定模型 — 效应量与样本量 |
| ③ | 小样本、方差未知时的均值估计（t 分布 95% 置信区间） | 套圈模型 — 用同一方法重复估计 100 次 |
| ④ | 亚组陷阱与基线率，无标签探索 | 飞镖模型 · 排序地图模型 · 遮字复原模型 |
| ⑤ | 事先信息封存验证，AI 引入各阶段分析 | 封存评分模型 |

- 对决主题：“仅凭疫情初期信息能否提前指认逃逸变异？” → 结果 **C（有条件）**，判定保留
- 页面末尾附有可搜索的**知识索引**（56 个点·66 个关系）以及**本体·文献包**（12 个文件的 ZIP）

## 如何读数字

- 画面中的模拟实验数值均为**固定随机种子的说明用模型**，并非实际测量值。每个画布上都标有 `说明用模型 · 非真实数据` 标记。
- 仅从文献引用的数值带有脚注编号，页脚来源表中提供原文链接。
- ③步示例取自 Pagano·Gauvreau, *Principles of Biostatistics*（第 2 版，Duxbury, 2000）置信区间章节的 “Antacids and plasma aluminum level” 例题，单位 µg/L 也是原例题的单位。
- 参考文献共 12 条，其中二手资料仅 1 条，即企业案例资料（正文脚注中已注明）。其余为学术期刊论文、机构官方文章及教材。
- 本仓库资料仅供教育用途，不作为医学判断或投资判断的依据。

## 文件

| 文件 | 内容 |
|---|---|
| `01_clinical_stats_ai.html` | 第 01 篇正文（单一 HTML，外部请求仅字体一个） |
| `IMG_01_clinical_stats_ai.md` | 图像制作说明书 — 待新绘 3 张图的提示词与采用流程 |
| `COVER_01_clinical_stats_ai.md` | 文章封面指令（韩文指令 + 英文提示词 + 收到后检查清单） |
| `cover_manifest.json` | 封面·场景图、本体位置、译文语言现状 |
| `docs/REVIEW_01_personas.md` | 六位人物角色的审阅结果与修改记录 |
| `assets/img/` | 封面·背景·结尾图及缩略图与分享预览 |
| `index.html` | 临时指引 — 前往第 01 篇。第 2 篇发布后将替换为目录页 |

## 图

| 键 | 尺寸 | 位置 |
|---|---|---|
| `cover_01` | 1920×1080 | 文章封面 — 套圈（桩子固定，圈会移动） |
| `bg_01` | 1920×720 | 首屏背景（无人物） |
| `sc_01_outro` | 1200×800 | 结尾 — 黑板上仅有两根长度不同的棍 |
| `cover_01_thumb` | 600×400 | 目录缩略图 |
| `cover_01_og` | 1200×630 | 分享预览 |

三张图均以 16 位 RPG 像素画制作。图片以 WebP 格式（合计约 574 KB）存于 `assets/img/`，HTML 通过相对路径调用——HTML 与 `assets/` 文件夹须一同搬移。若图片无法加载，会显示带说明的替代框，不影响页面功能。角色的 16 种表情取自角色包，已内嵌于 HTML 中（96px，约 86 KB）。

## 检查记录

| 项目 | 结果 |
|---|---|
| 控制台错误 | 0 |
| 外部请求 | 字体（IBM Plex Sans KR）一个 |
| 浏览器存储 | 使用 0 |
| 数据块 | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` 全部解析通过 · 点 56·关系 66 · 断开的关系 0 · 孤立点 0 |
| 包 ZIP | 通过 — 12 个文件，压缩检查无异常 |
| 图片加载 | 通过 — 390·1280px 下三张图均正常显示 |
| 390px 横向溢出 | 通过 — 在实际 Chrome 中 `scrollWidth === 390`，溢出元素 0 个（1280·768px 也无溢出） |
| 角色评审 | 六人平均 **4.33** / 5.0（修改前 3.25 → 第一轮 3.92 → 第二轮 4.33） |

## 许可协议

文档与代码请咨询作者。**角色（博士·助手 Haru·果蝇研究员·算盘宝）的名称、设定与图像归版权人安尚善所有，未经许可不得使用。**

截至 2026-11-20

---

<a id="ja"></a>

# 保健統計研究室 (health_stats_lab)

保健統計を非専門の読者が最後まで読めるようにする研究室の解説ダッシュボードシリーズです。各編は**外部ライブラリのない単一HTMLファイル**で、ダブルクリックで直接開けます。

文 · アン・サンソン ([紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (株)M-Robo 代表

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [すぐ見る](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## 目次

| 番号 | タイトル | 分野 | ファイル |
|---|---|---|---|
| 01 | 新薬はどんな数字で承認されるのか — 臨床試験の統計とAI | 統計学(主) · 人工知能(補助) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.ja.html) |

## 01編の構成

前臨床から承認後の第4相までの関門を掛け算の構造として見て、通過・脱落を分ける統計的判定規則を学び、分散の分からない小標本の平均を実際に計算してみます。最後にAIを入れると、どの部分が単純になり、どこがそのまま残るのかを見分けます。

| 段階 | 扱う内容 | 直接いじるモデル |
|---|---|---|
| ① | 新薬開発と臨床試験の全過程 | 関門通過モデル — 候補はどこで減るのか |
| ② | 臨床での統計的仮説検定、事例数に基づく設計 | 判定モデル — 効果サイズと標本数 |
| ③ | 分散の分からない小標本の平均推定 (t分布95%信頼区間) | 輪投げモデル — 同じ方法で100回推定 |
| ④ | 下位集団の罠・基礎比率、ラベルなしの探索 | ダーツモデル · 順序地図モデル · 隠された場所の復元モデル |
| ⑤ | 事前情報の封印検証、AI導入段階ごとの分析 | 封印採点モデル |

- 対決テーマ: 「パンデミック初期の情報だけで回避変異を先に指名できるか」→ 結果 **C(条件付き)**、判定保留
- ページ末尾に検索可能な**知識索引** (点56・関係66) と**オントロジー・書誌パッケージ** (12ファイルのZIP) を収録

## 数字を読む規則

- 画面のシミュレーション数値はすべて**シードを固定した説明用モデル**で、実際の測定値ではありません。キャンバスごとに `説明用モデル・実データではない` の表示が付いています。
- 文献から取った数値だけに脚注番号が付き、末尾の出典表に原文リンクがあります。
- ③段階の例はPagano・Gauvreau, *Principles of Biostatistics* 第2版(Duxbury, 2000)の信頼区間の章にある 'Antacids and plasma aluminum level' の例題で、単位µg/Lも原例題の単位です。
- 参考文献は12件で、二次資料は企業の事例資料1件だけです(脚注にそう書いています)。残りは学術誌の論文・機関の公式文書・教科書です。
- このリポジトリの資料は教育用で、医学的判断や投資判断の根拠ではありません。

## ファイル

| ファイル | 内容 |
|---|---|
| `01_clinical_stats_ai.html` | 01編本文 (単一HTML、外部リクエストはフォント1つ) |
| `IMG_01_clinical_stats_ai.md` | 画像制作仕様書 — 新たに描く絵3枚のプロンプトと反映手順 |
| `COVER_01_clinical_stats_ai.md` | 記事の表紙指示文 (韓国語の指示 + 英語プロンプト + 受け取った後の点検リスト) |
| `cover_manifest.json` | 表紙・場面の絵、オントロジーの位置、翻訳言語の状況 |
| `docs/REVIEW_01_personas.md` | ペルソナ6名の検収結果と反映記録 |
| `assets/img/` | 表紙・背景・アウトロの絵とサムネイル・共有プレビュー |
| `index.html` | 仮の案内 — 01編へ移動。2編ができたら目次ページに置き換えます |

## 図

| キー | サイズ | 位置 |
|---|---|---|
| `cover_01` | 1920×1080 | 記事の表紙 — 輪投げ(杭は固定、輪が動く) |
| `bg_01` | 1920×720 | ヒーローの後ろの背景 (人物なし) |
| `sc_01_outro` | 1200×800 | アウトロ — 黒板に長さの違う棒が2本あるだけ |
| `cover_01_thumb` | 600×400 | 目次のサムネイル |
| `cover_01_og` | 1200×630 | 共有プレビュー |

3枚とも16ビットRPGのドット絵で制作しました。絵は `assets/img/` にWebP(合計約574 KB)で置き、HTMLから相対パスで呼び出しています — HTMLと `assets/` フォルダは一緒に移動する必要があります。絵が読み込めない場合は説明入りの代替ボックスが代わりに表示されるので、ページの機能には影響しません。キャラクターの表情16種はキャラクターパックから抜き出し、HTMLに埋め込みました(96px、約86 KB)。

## 点検記録

| 項目 | 結果 |
|---|---|
| コンソールエラー | 0 |
| 外部リクエスト | フォント(IBM Plex Sans KR) 1つ |
| ブラウザ保存領域 | 使用 0 |
| データブロック | `kg-raw`・`kg-ld`・`refs-csl`・`page-meta` すべて解析OK · 点56・関係66 · 途切れた関係0 · 孤立点0 |
| パッケージZIP | 合格 — 12ファイル、圧縮検査に異常なし |
| 絵の読み込み | 合格 — 390・1280pxで3枚とも正常に表示 |
| 390pxで横あふれ | 合格 — 実際のChromeで `scrollWidth === 390`、あふれる要素0個 (1280・768pxでもあふれなし) |
| ペルソナ評価 | 6名の平均 **4.33** / 5.0 (反映前 3.25 → 1次 3.92 → 2次 4.33) |

## ライセンス

文書とコードは著者にお問い合わせください。**キャラクター(博士・助手ハル・ショウジョウバエ研究員・アバボット)の名前・設定・絵は著作権者のアン・サンソンに帰属し、許可なく使用できません。**

基準時点 2026-11-20

---

<a id="uz"></a>

# Sogʻliqni saqlash statistikasi laboratoriyasi (health_stats_lab)

Sogʻliqni saqlash statistikasini mutaxassis boʻlmagan oʻquvchi oxirigacha oʻqiy oladigan qilib yaratilgan tadqiqot laboratoriyasi sharhlar paneli seriyasi. Har bir qism **tashqi kutubxonasiz yagona HTML fayl** boʻlib, ikki marta bosish bilan ochiladi.

Muallif: Ahn Sangsun ([tanishtiruv](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · M-Robo kompaniyasi rahbari

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi variantda koʻriladi.

- Tanlash: sahifa tepasidagi menyudagi 🌐 til tanlagichida yoki pastki oʻng burchakdagi 🌐 bannerda tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganingizda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtadi. Tarjima manziliga kirsangiz, shu holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Til fayli `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Koʻrish](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Mundarija

| Raqam | Sarlavha | Soha | Fayllar |
|---|---|---|---|
| 01 | Yangi dori qanday raqamlar bilan ruxsat oladi — klinik sinovlarning statistikasi va sun'iy intellekt | Statistika (asosiy) · sun'iy intellekt (yordamchi) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.uz.html) |

## 01-qism tarkibi

Preklinikadan 4-bosqich klinik kuzatuvgacha boʻlgan toʻsiqlarni koʻpaytirish tuzilmasi sifatida koʻrib chiqamiz, oʻtish va rad etishni ajratadigan statistik qaror qoidasini oʻrganamiz, keyin dispersiyasi nomaʼlum kichik namuna oʻrtachasini oʻzimiz hisoblaymiz. Oxirida sun'iy intellekt qoʻshilganda qaysi bosqich soddalashadi va qaysi biri oʻzgarmay qolishini ajratamiz.

| Bosqich | Nima qilamiz | Qoʻlda sinaladigan model |
|---|---|---|
| ① | Dori ishlab chiqish va klinik sinovlarning butun jarayoni | Toʻsiqdan oʻtish modeli — nomzodlar qayerda kamayadi |
| ② | Klinikada statistik gipoteza sinovi, voqealar soniga asoslangan loyiha | Qaror modeli — effekt kattaligi va namuna soni |
| ③ | Dispersiyasi nomaʼlum kichik namunada oʻrtacha bahosi (t taqsimot, 95% ishonch oraligʻi) | Halqa tashlash modeli — xuddi shu usul bilan 100 marta baholash |
| ④ | Kichik guruh tuzogʻi va asos foizi, belgisiz qidiruv | Nishon modeli · tartib xaritasi modeli · niqoblangan harfni tiklash modeli |
| ⑤ | Oldindan maʼlumotni muhrlangan tekshirish, sun'iy intellekt joriy etish bosqichlarini tahlil qilish | Muhrlangan baholash modeli |

- Bellashuv mavzusi: “Pandemiyaning dastlabki maʼlumoti bilan qochuvchi mutatsiyani oldindan nomlash mumkinmi” → natija **C (shartli)**, hukm kechiktirildi
- Sahifa oxirida qidiriladigan **bilimlar indeksi** (56 nuqta, 66 bogʻlanish) va **ontologiya va bibliografiya toʻplami** (12 fayldan iborat ZIP) mavjud

## Raqamlarni oʻqish qoidasi

- Ekrandagi simulyatsiya raqamlari barchasi **tasodifiy urugʻi qotirilgan tushuntirish modellari** boʻlib, haqiqiy oʻlchov natijalari emas. Har bir kanvada `Tushuntirish modeli · haqiqiy maʼlumot emas` belgisi bor.
- Faqat adabiyotdan olingan raqamlarga izoh raqami qoʻyilgan, pastki manbalar jadvalida asl havolalar bor.
- ③-bosqich misoli Pagano·Gauvreau, *Principles of Biostatistics* 2-nashri (Duxbury, 2000) ishonch oraligʻi bobidagi ‘Antacids and plasma aluminum level’ namunasi, µg/L birligi ham asl namunadagidek.
- Adabiyotlar roʻyxati 12 ta, ikkilamchi manba faqat 1 ta kompaniya keys maʼlumoti (izohda shunday yozilgan). Qolganlari ilmiy jurnal maqolalari, tashkilotlarning rasmiy matnlari va darsliklar.
- Bu omborning maʼlumotlari taʼlim uchun boʻlib, tibbiy yoki investitsion qarorlar uchun asos emas.

## Fayllar

| Fayllar | Mazmun |
|---|---|
| `01_clinical_stats_ai.html` | 01-qism asosiy matni (yagona HTML, tashqi soʻrov — bitta shrift) |
| `IMG_01_clinical_stats_ai.md` | Rasm ishlab chiqarish spetsifikatsiyasi — yangi chiziladigan 3 rasm uchun prompt va joriy etish tartibi |
| `COVER_01_clinical_stats_ai.md` | Maqola muqovasi koʻrsatmasi (koreyscha koʻrsatma + inglizcha prompt + olingandan keyingi tekshiruv roʻyxati) |
| `cover_manifest.json` | Muqova va sahna rasmlari, ontologiyadagi oʻrni, tarjima tillari holati |
| `docs/REVIEW_01_personas.md` | Olti persona tekshiruvi natijalari va joriy etish yozuvi |
| `assets/img/` | Muqova, fon va xulosa rasmlari hamda kichik rasm va ulashish oldindan koʻrinishi |
| `index.html` | Vaqtinchalik xabar — 01-qismga oʻting. 2-qism chiqqanda mundarija sahifasi bilan almashtiriladi |

## Rasm

| Kalit | Oʻlcham | Joy |
|---|---|---|
| `cover_01` | 1920×1080 | Maqola muqovasi — halqa tashlash (qoziq qotirilgan, halqa harakatlanadi) |
| `bg_01` | 1920×720 | Hero ortidagi fon (odam yoʻq) |
| `sc_01_outro` | 1200×800 | Xulosa — doskada uzunligi turli 2 ta chiziq xolos |
| `cover_01_thumb` | 600×400 | Mundarija kichik rasmi |
| `cover_01_og` | 1200×630 | Ulashish oldindan koʻrinishi |

Uchala rasm 16-bit RPG piksel-artda ishlangan. Rasmlar `assets/img/` ichida WebP (jami taxminan 574 KB) holda saqlanadi va HTMLda nisbiy yoʻl bilan chaqiriladi — HTML va `assets/` papkasi birga koʻchirilishi kerak. Rasm yuklanmasa, oʻrniga tavsifli oʻrin koʻrinadi, sahifa ishlashiga taʼsir qilmaydi. Qahramon mimikasining 16 varianti personajlar paketidan olinib HTML ichiga joylashtirilgan (96px, taxminan 86 KB).

## Tekshiruv yozuvi

| Band | Natija |
|---|---|
| Konsol xatolari | 0 |
| Tashqi soʻrovlar | Shrift (IBM Plex Sans KR) bitta |
| Brauzer xotirasi | Foydalanilmaydi (0) |
| Maʼlumot bloklari | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` barchasi parsing oʻtdi · nuqta 56·bogʻlanish 66 · uzilgan bogʻlanish 0 · yakka nuqta 0 |
| ZIP toʻplam | Oʻtdi — 12 fayl, arxiv tekshiruvida xato yoʻq |
| Rasmlarni yuklash | Oʻtdi — 390 va 1280px da uchala rasm ham toʻgʻri koʻrinadi |
| 390px da gorizontal chiqib ketish | Oʻtdi — haqiqiy Chrome da `scrollWidth === 390`, chiqib ketgan element 0 ta (1280 va 768px da ham chiqish yoʻq) |
| Persona bahosi | Olti kishi oʻrtachasi **4.33** / 5.0 (tuzatishdan oldin 3.25 → 1-tur 3.92 → 2-tur 4.33) |

## Litsenziya

Hujjat va kod uchun muallifga murojaat qiling. **Personajlar (doktor, yordamchi Haru, drosophila tadqiqotchisi, AbaBot) nomi, sozlamasi va rasmlari muallif Ahn Sangsunga tegishli va ruxsatsiz ishlatilishi mumkin emas.**

Hisob sanasi 2026-11-20

---

<a id="ru"></a>

# Лаборатория статистики здоровья (health_stats_lab)

Серия исследовательских панелей объяснений, которая помогает читателю без специальной подготовки дочитать статистику здоровья до конца. Каждый выпуск — **один HTML-файл без внешних библиотек**, открывается двойным щелчком.

Текст · Ан Сансун ([о себе](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · генеральный директор M-Robo

## Язык

Эта серия доступна на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 языка или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом заходе на корейскую страницу, если язык браузера поддерживается, страница перейдёт на соответствующую языковую версию. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы открыть сразу на нужном языке, добавьте к адресу что-то вроде `?lang=en`.
- Имя языкового файла имеет вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Открыть](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Оглавление

| Номер | Название | Область | Файлы |
|---|---|---|---|
| 01 | Какими числами одобряют новый препарат — статистика клинических испытаний и ИИ | Статистика (основа) · искусственный интеллект (вспомогательно) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.ru.html) |

## Состав выпуска 01

Рассматриваем этапы от доклинических исследований до постмаркетингового наблюдения фазы 4 как произведение вероятностей, изучаем статистические правила, по которым решается прохождение и отсев, затем сами вычисляем среднее по малой выборке с неизвестной дисперсией. В конце добавляем ИИ и выясняем, на каких этапах он упрощает работу, а где ничего не меняется.

| Этап | Что разбираем | Модель, с которой можно работать |
|---|---|---|
| ① | Весь путь разработки лекарства и клинических испытаний | Модель прохождения барьеров — где отсеиваются кандидаты |
| ② | Статистическая проверка гипотез в клинике, планирование по числу событий | Модель решения — размер эффекта и размер выборки |
| ③ | Оценка среднего по малой выборке с неизвестной дисперсией (95% доверительный интервал по t-распределению) | Модель бросания колец — 100 оценок тем же методом |
| ④ | Ловушки подгрупп, базовый уровень, поиск без меток | Модель дартса · модель карты порядка · модель восстановления закрытого символа |
| ⑤ | Проверка с запечатанной предварительной информацией, анализ по этапам внедрения ИИ | Модель запечатанной оценки |

- Тема поединка: «Можно ли по начальной информации пандемии заранее указать вариант, уходящий от иммунитета» → итог **C (условно)**, вердикт отложен
- В конце страницы: ищущийся **указатель знаний** (56 точек, 66 связей) и **пакет онтологии и библиографии** (ZIP из 12 файлов)

## Правила чтения чисел

- Все числа модельных экспериментов на экране — **объяснительная модель с фиксированным seed**, а не реальные измерения. На каждом холсте стоит метка `Учебная модель · не реальные данные`.
- Снабжены сносками номера только числа, взятые из литературы; в таблице источников внизу есть ссылки на оригиналы.
- Пример шага ③ — «Antacids and plasma aluminum level» из главы о доверительных интервалах в Pagano и Gauvreau, *Principles of Biostatistics*, 2-е изд. (Duxbury, 2000); единица µg/L тоже из исходного примера.
- В списке 12 источников, из них только 1 вторичный — кейс-материал компании (в сноске так и указано). Остальное — научные статьи, официальные тексты учреждений и учебники.
- Материалы этого репозитория предназначены для обучения и не являются основанием для медицинских или инвестиционных решений.

## Файлы

| Файлы | Содержание |
|---|---|
| `01_clinical_stats_ai.html` | Текст выпуска 01 (один HTML, внешний запрос только для одного шрифта) |
| `IMG_01_clinical_stats_ai.md` | Спецификация иллюстраций — промпты трёх новых рисунков и порядок внедрения |
| `COVER_01_clinical_stats_ai.md` | Инструкция для обложки статьи (инструкция на корейском + промпт на английском + список проверки после получения) |
| `cover_manifest.json` | Обложка и сценические иллюстрации, положение в онтологии, состояние переводов |
| `docs/REVIEW_01_personas.md` | Результаты проверки шестью персонажами и журнал внесённых правок |
| `assets/img/` | Иллюстрации для обложки, фона и концовки, миниатюры и превью для публикации |
| `index.html` | Временная подсказка — переход к выпуску 01. Когда появится выпуск 2, страница оглавления заменит её |

## Рисунок

| Ключ | Размер | Место |
|---|---|---|
| `cover_01` | 1920×1080 | Обложка статьи — бросание колец (колышек неподвижен, кольцо двигается) |
| `bg_01` | 1920×720 | Фон за героем (без людей) |
| `sc_01_outro` | 1200×800 | Концовка — на доске только две палочки разной длины |
| `cover_01_thumb` | 600×400 | Миниатюра в оглавлении |
| `cover_01_og` | 1200×630 | Превью для публикации |

Все три рисунка выполнены в пиксель-арте 16-бит RPG. Рисунки лежат в `assets/img/` в формате WebP (всего около 574 KB), и HTML подгружает их по относительному пути — HTML и папку `assets/` нужно переносить вместе. Если рисунок не загрузился, вместо него появляется блок с описанием, на работу страницы это не влияет. 16 выражений персонажей взяты из набора персонажей и встроены в HTML (96px, около 86 KB).

## Журнал проверок

| Пункт | Результат |
|---|---|
| Ошибки консоли | 0 |
| Внешние запросы | Один шрифт (IBM Plex Sans KR) |
| Хранилище браузера | Не используется (0) |
| Блоки данных | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` все разбираются · 56 точек, 66 связей · разорванных связей 0 · изолированных точек 0 |
| ZIP пакета | Пройдено — 12 файлов, ошибок сжатия нет |
| Загрузка рисунков | Пройдено — все три рисунка отображаются корректно при 390 и 1280px |
| Горизонтальный выход за 390px | Пройдено — в реальном Chrome `scrollWidth === 390`, элементов за пределами 0 (при 1280 и 768px тоже без выхода) |
| Оценка персонажами | Среднее по шести персонажам **4.33** / 5.0 (до правок 3.25 → 1-я правка 3.92 → 2-я правка 4.33) |

## Лицензия

По документам и коду обращайтесь к автору. **Имена, описания и изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот) принадлежат автору Ан Сансуну и не могут использоваться без разрешения.**

Состояние на 2026-11-20

---

<a id="vi"></a>

# Phòng thí nghiệm Thống kê y tế (health_stats_lab)

Đây là loạt bảng điều khiển giải thích của phòng thí nghiệm nhằm giúp người không chuyên đọc hết thống kê y tế. Mỗi phần là **một tệp HTML đơn không cần thư viện ngoài**, nhấp đúp là mở được ngay.

Viết bởi Ahn Sangsun ([giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · Giám đốc điều hành M-Robo

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: dùng ô 🌐 chọn ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `01_clinical_stats_ai.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.html) |
| English | `01_clinical_stats_ai.en.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.en.html) |
| 中文 | `01_clinical_stats_ai.zh.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.zh.html) |
| 日本語 | `01_clinical_stats_ai.ja.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ja.html) |
| Oʻzbekcha | `01_clinical_stats_ai.uz.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.uz.html) |
| Русский | `01_clinical_stats_ai.ru.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.ru.html) |
| Tiếng Việt | `01_clinical_stats_ai.vi.html` | [Xem ngay](https://adminmrobo.github.io/health_stats_lab/01_clinical_stats_ai.vi.html) |
<!-- /i18n:langtable -->

## Mục lục

| Số | Tiêu đề | Lĩnh vực | Tệp |
|---|---|---|---|
| 01 | Thuốc mới được phê duyệt bằng những con số nào — thống kê thử nghiệm lâm sàng và AI | Thống kê học (chính) · Trí tuệ nhân tạo (hỗ trợ) | [`01_clinical_stats_ai.html`](01_clinical_stats_ai.vi.html) |

## Cấu trúc tập 01

Xem các cửa ải từ tiền lâm sàng đến pha 4 sau phê duyệt như một cấu trúc nhân, học các quy tắc phán định thống kê để đạt hay trượt, rồi tự tính trung bình của mẫu nhỏ khi chưa biết phương sai. Cuối cùng, khi đưa AI vào, ta xác định được chỗ nào trở nên đơn giản và chỗ nào vẫn giữ nguyên.

| Giai đoạn | Đối tượng | Mô hình có thể thao tác trực tiếp |
|---|---|---|
| ① | Toàn bộ quy trình phát triển thuốc và thử nghiệm lâm sàng | Mô hình qua cửa — ứng viên giảm ở đâu |
| ② | Kiểm định giả thuyết thống kê trong lâm sàng, thiết kế dựa trên số sự kiện | Mô hình phán định — kích thước hiệu quả và cỡ mẫu |
| ③ | Ước lượng trung bình mẫu nhỏ khi chưa biết phương sai (khoảng tin cậy 95% theo phân phối t) | Mô hình ném vòng — ước lượng 100 lần theo cùng một cách |
| ④ | Bẫy nhóm con, tỷ lệ nền, tìm kiếm không nhãn | Mô hình phi tiêu · mô hình bản đồ trình tự · mô hình khôi phục vị trí bị che |
| ⑤ | Kiểm chứng bịt kín thông tin trước, phân tích từng giai đoạn khi đưa AI vào | Mô hình chấm điểm niêm phong |

- Chủ đề đối đầu: “Có thể nhận diện trước biến thể né tránh chỉ từ thông tin giai đoạn đầu đại dịch không” → kết quả **C (có điều kiện)**, hoãn phán định
- Cuối trang có **chỉ mục tri thức** (56 điểm · 66 quan hệ) có thể tìm kiếm và **gói bản thể học · thư mục** (ZIP 12 tệp)

## Quy tắc đọc số liệu

- Mọi số liệu mô phỏng trên màn hình đều là **mô hình minh họa với seed cố định**, không phải giá trị đo thật. Mỗi canvas đều có nhãn `mô hình minh họa · không phải dữ liệu thật`.
- Chỉ những số lấy từ tài liệu mới có số chú thích, và bảng nguồn ở chân trang có liên kết nguyên văn.
- Ví dụ bước ③ là ví dụ “Antacids and plasma aluminum level” trong chương khoảng tin cậy của Pagano·Gauvreau, *Principles of Biostatistics* ấn bản 2 (Duxbury, 2000), và đơn vị µg/L cũng là đơn vị của ví dụ gốc.
- Tài liệu tham khảo gồm 12 mục, trong đó nguồn thứ cấp chỉ có 1 mục là tài liệu tình huống doanh nghiệp (đã ghi rõ trong chú thích). Phần còn lại là bài báo học thuật, bài công bố chính thức của tổ chức, và giáo trình.
- Tài liệu trong kho này chỉ phục vụ giáo dục và không phải căn cứ cho phán đoán y khoa hay đầu tư.

## Tệp

| Tệp | Nội dung |
|---|---|
| `01_clinical_stats_ai.html` | Tập 01 nội dung (HTML đơn, chỉ một yêu cầu bên ngoài là phông chữ) |
| `IMG_01_clinical_stats_ai.md` | Đặc tả sản xuất hình ảnh — prompt của 3 hình mới cần vẽ và quy trình áp dụng |
| `COVER_01_clinical_stats_ai.md` | Chỉ dẫn ảnh bìa bài (chỉ dẫn tiếng Hàn + prompt tiếng Anh + danh sách kiểm tra sau khi nhận) |
| `cover_manifest.json` | Hình bìa và cảnh, vị trí trong ontology, tình trạng ngôn ngữ bản dịch |
| `docs/REVIEW_01_personas.md` | Kết quả thẩm định của sáu persona và nhật ký áp dụng |
| `assets/img/` | Hình bìa, nền và outro cùng ảnh thu nhỏ và xem trước khi chia sẻ |
| `index.html` | Thông báo tạm — chuyển sang tập 01. Khi có tập 2 sẽ thay bằng trang mục lục |

## Hình

| Khóa | Kích thước | Vị trí |
|---|---|---|
| `cover_01` | 1920×1080 | Ảnh bìa bài — ném vòng (cọc cố định, vòng di chuyển) |
| `bg_01` | 1920×720 | Nền sau hero (không có nhân vật) |
| `sc_01_outro` | 1200×800 | Outro — trên bảng chỉ có hai thanh dài khác nhau |
| `cover_01_thumb` | 600×400 | Ảnh thu nhỏ mục lục |
| `cover_01_og` | 1200×630 | Xem trước khi chia sẻ |

Cả ba hình đều được làm theo phong cách pixel art RPG 16-bit. Hình được đặt ở `assets/img/` dạng WebP (tổng khoảng 574 KB) và HTML gọi bằng đường dẫn tương đối — phải chuyển cả HTML và thư mục `assets/` cùng nhau. Nếu không tải được hình, một khung thay thế có mô tả sẽ hiện ra nên chức năng trang không bị ảnh hưởng. 16 biểu cảm nhân vật được lấy từ bộ nhân vật và nhúng sẵn trong HTML (96px, khoảng 86 KB).

## Ghi chép kiểm tra

| Hạng mục | Kết quả |
|---|---|
| Lỗi console | 0 |
| Yêu cầu bên ngoài | Một phông chữ (IBM Plex Sans KR) |
| Kho lưu trữ trình duyệt | Dùng 0 |
| Khối dữ liệu | `kg-raw`·`kg-ld`·`refs-csl`·`page-meta` đều phân tích cú pháp thành công · 56 điểm·66 quan hệ · đứt quan hệ 0 · điểm cô lập 0 |
| Gói ZIP | Đạt — 12 tệp, kiểm tra nén không có lỗi |
| Tải hình | Đạt — cả ba hình hiển thị bình thường ở 390·1280px |
| Tràn ngang 390px | Đạt — trên Chrome thực tế `scrollWidth === 390`, 0 phần tử bị tràn (cũng không tràn ở 1280·768px) |
| Đánh giá persona | Trung bình sáu người **4.33** / 5.0 (trước khi áp dụng 3.25 → lần 1 3.92 → lần 2 4.33) |

## Giấy phép

Về tài liệu và mã nguồn, vui lòng liên hệ tác giả. **Tên, thiết lập và hình của nhân vật (Tiến sĩ·trợ lý Haru·Nhà nghiên cứu Ruồi giấm·AbaBot) thuộc về tác giả Ahn Sangsun và không được sử dụng khi chưa có sự cho phép.**

Thời điểm chuẩn 2026-11-20
