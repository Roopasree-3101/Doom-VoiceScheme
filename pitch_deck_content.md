
<!--
════════════════════════════════════════════════════════════════════
  VOICESCHEME — OFFICIAL PITCH DECK
  Scaler × Wispr Flow | Build for Bharat Hackathon | Round 2
  Author : Roopa Sree  |  Team : Doom-VoiceScheme
  Theme  : Public Infrastructure & Civic Services
  How to use: Copy each slide into Canva / Google Slides / PowerPoint
════════════════════════════════════════════════════════════════════
-->

---

# VOICESCHEME
## Multilingual Voice-First Welfare Discovery for India

&nbsp;

> **"Unlocking Bharat's Civic Welfare Through the Power of Voice"**

&nbsp;

| | |
|---|---|
| **Hackathon** | Scaler × Wispr Flow — Build for Bharat, Round 2 |
| **Theme** | Public Infrastructure & Civic Services |
| **Author** | Roopa Sree (Doom-VoiceScheme) |
| **Date** | November 2026 |

&nbsp;

---
---

&nbsp;

# SLIDE 1 — THE PROBLEM

&nbsp;

## ₹1.5 Lakh Crore Allocated. Crores of Citizens Still Excluded.

&nbsp;

> Every year, the Government of India allocates over **₹1.5 lakh crore** in Direct Benefit
> Transfers across 300+ welfare schemes. Yet the people who need them most — cannot reach them.

&nbsp;

### The Three Barriers Blocking Access

&nbsp;

```
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│   BARRIER 1 — LITERACY & LANGUAGE                                       │
│   ─────────────────────────────────────────────────────────────────     │
│   Existing portals like myscheme.gov.in require English forms,          │
│   dropdown filters, and bureaucratic terminology that 300 million       │
│   rural citizens cannot navigate.                                       │
│                                                                         │
│   BARRIER 2 — EXPLOITATION BY MIDDLEMEN                                 │
│   ─────────────────────────────────────────────────────────────────     │
│   Illiterate citizens pay ₹200 – ₹1,000 to cyber café agents           │
│   just to find out what schemes they are eligible for.                  │
│   Many are misdirected or denied access entirely.                       │
│                                                                         │
│   BARRIER 3 — ELIGIBILITY COMPLEXITY                                    │
│   ─────────────────────────────────────────────────────────────────     │
│   Schemes have precise eligibility rules — landholding limits,          │
│   age brackets, income ceilings — that citizens cannot translate        │
│   into government database filters by themselves.                       │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

&nbsp;

### Who Is Affected?

| Citizen Group | Population | Schemes They Miss |
|---|---|---|
| Marginal & Small Farmers | 120 Million+ | PM Kisan, PM Fasal Bima |
| BPL Families (Rural & Urban) | 150 Million+ | Ayushman Bharat, PM Awas |
| Artisans & Daily-Wage Workers | 80 Million+ | PM Vishwakarma, MGNREGA |
| Widows, Elderly & Students | 50 Million+ | NSAP Pension, Scholarships |

&nbsp;

---
---

&nbsp;

# SLIDE 2 — THE SOLUTION

&nbsp;

## VoiceScheme — Speak Your Situation. Discover Your Rights.

&nbsp;

> **No typing. No forms. No middlemen. Just one tap on a microphone.**

&nbsp;

### How It Works — 3 Steps

&nbsp;

```
        STEP 1                    STEP 2                    STEP 3
   ─────────────────        ─────────────────        ─────────────────
   │                │        │                │        │                │
   │   🎙️  SPEAK    │  ───►  │  🧠  MATCH    │  ───►  │  🔊  RECEIVE  │
   │                │        │                │        │                │
   │  Citizen taps  │        │  Offline Indic │        │  Spoken voice  │
   │  microphone &  │        │  NLP extracts  │        │  reply + visual │
   │  speaks freely │        │  occupation,   │        │  scheme cards  │
   │  in their own  │        │  family status,│        │  with docs,    │
   │  mother tongue │        │  land, income  │        │  eligibility & │
   │                │        │  — no API keys │        │  apply links   │
   └────────────────┘        └────────────────┘        └────────────────┘
     Hindi · Telugu              Deterministic            Regional TTS
     Tamil · English             Rule-Based NLP           Audio + Cards
```

&nbsp;

### Real Example — What a Farmer Says vs What VoiceScheme Does

&nbsp;

| | |
|---|---|
| **Citizen speaks:** | *"I am a small farmer with 2 acres in Karnataka. My paddy crop was damaged by rains."* |
| **VoiceScheme extracts:** | Occupation → Farmer · Land → 2 acres · Distress → Crop loss |
| **VoiceScheme returns:** | PM Fasal Bima Yojana + PM Kisan Samman Nidhi |
| **Citizen hears:** | Full scheme details read aloud in their language with documents needed |
| **Time taken:** | Under 3 seconds |

&nbsp;

---
---

&nbsp;

# SLIDE 3 — PRODUCT WALKTHROUGH

&nbsp;

## A Complete Voice-First Experience — Four Languages, One Interface

&nbsp;

### Screen 1 — The Voice Hub

```
  ┌────────────────────────────────────────────────────────────────┐
  │  🎙️ VoiceScheme                          [ EN | हिंदी | తెలుగు | தமிழ் ] │
  ├────────────────────────────────────────────────────────────────┤
  │                                                                │
  │            ┌─────────────────────────┐                        │
  │            │                         │                        │
  │            │   🎤  [MIC BUTTON]      │  ◄── Pulsing orange    │
  │            │   Tap to speak          │      glow animation    │
  │            │                         │                        │
  │            └─────────────────────────┘                        │
  │                                                                │
  │  ┌──────────────────────────────────────────────────────────┐  │
  │  │  Live Voice Transcript          Lang: AUTO               │  │
  │  │  "I am a farmer, my crop was damaged by heavy rains..."  │  │
  │  └──────────────────────────────────────────────────────────┘  │
  │                                                                │
  │  🔊 VoiceScheme Speaks:                     [Replay Audio]    │
  │  "Namaste! You qualify for 2 key schemes. The primary         │
  │   scheme is PM Fasal Bima, which provides..."                 │
  │                                                                │
  └────────────────────────────────────────────────────────────────┘
```

&nbsp;

### Screen 2 — Dynamic Scheme Cards (rendered in the user's language)

```
  ┌───────────────────────┐  ┌───────────────────────┐  ┌───────────────────────┐
  │  AGRICULTURE          │  │  HEALTHCARE           │  │  LIVELIHOOD           │
  │  Govt of India        │  │  Govt of India        │  │  Govt of India        │
  │                       │  │                       │  │                       │
  │  PM Fasal Bima        │  │  Ayushman Bharat      │  │  PM Vishwakarma       │
  │  Yojana               │  │  PM-JAY               │  │  Yojana               │
  │                       │  │                       │  │                       │
  │  BENEFIT              │  │  BENEFIT              │  │  BENEFIT              │
  │  100% crop loss       │  │  ₹5,00,000 free       │  │  ₹15,000 toolkit +    │
  │  compensation         │  │  health cover/year    │  │  ₹3L loan @ 5%        │
  │                       │  │                       │  │                       │
  │  ELIGIBILITY          │  │  ELIGIBILITY          │  │  ELIGIBILITY          │
  │  ✓ Notified crops     │  │  ✓ BPL families       │  │  ✓ 18 trade crafts    │
  │  ✓ Report in 72 hrs   │  │  ✓ No family size cap │  │  ✓ Age 18+ years      │
  │                       │  │                       │  │                       │
  │  [🔊 Listen] [Apply→] │  │  [🔊 Listen] [Apply→] │  │  [🔊 Listen] [Apply→] │
  └───────────────────────┘  └───────────────────────┘  └───────────────────────┘
```

&nbsp;

### Language Support — What Each Language Understands

| Language | Script Detection | Romanized/Mixed Input | Native Script | TTS Audio |
|---|---|---|---|---|
| English (Indian) | ✅ | ✅ Hinglish | — | ✅ en-IN |
| Hindi | ✅ Devanagari | ✅ "hindi mai batao" | ✅ हिंदी | ✅ hi-IN |
| Telugu | ✅ Telugu script | ✅ "telugulo cheppu" | ✅ తెలుగు | ✅ te-IN |
| Tamil | ✅ Tamil script | ✅ "tamil il sollu" | ✅ தமிழ் | ✅ ta-IN |

&nbsp;

---
---

&nbsp;

# SLIDE 4 — TECHNOLOGY ARCHITECTURE

&nbsp;

## Built Entirely From Scratch. Zero Secret Keys. 100% Offline Core.

&nbsp;

### Full System Architecture

```
  ┌──────────────────────────────────────────────────────────────────────┐
  │                         CITIZEN DEVICE                               │
  │   Browser (Chrome / Edge)  ·  Any Smartphone  ·  Village Kiosk PC   │
  │                                                                      │
  │   ┌────────────────────────────────────────────────────────────┐     │
  │   │              FRONTEND  (HTML + Tailwind + JS)              │     │
  │   │                                                            │     │
  │   │  Web Speech API (STT)  ──►  Voice Transcript               │     │
  │   │  Language Selector     ──►  UI switches Hindi/Telugu/Tamil  │     │
  │   │  Audio Player          ◄──  gTTS MP3 stream from server    │     │
  │   │  Scheme Card Renderer  ◄──  JSON scheme data from API      │     │
  │   └────────────────────┬──────────────────────────────────────┘     │
  └───────────────────────▼───────────────────────────────────────────┘
                           │  HTTP POST /api/voice-query
                           ▼
  ┌──────────────────────────────────────────────────────────────────────┐
  │                      BACKEND  (Python · Flask)                       │
  │                                                                      │
  │   ┌──────────────────────────────────────────────────────────┐       │
  │   │                   CORE ENGINE MODULES                     │       │
  │   │                                                          │       │
  │   │  language_detector.py  ──  Unicode block → lang code    │       │
  │   │                            hi / te / ta / bn / en        │       │
  │   │                                                          │       │
  │   │  nlp_engine.py  ──────  Deterministic keyword mapping    │       │
  │   │                         1,200+ Indic vocab entries        │       │
  │   │                         Extracts: occupation, land,       │       │
  │   │                         income, age, gender, distress     │       │
  │   │                                                          │       │
  │   │  matching_engine.py  ─  Weighted scoring & ranking       │       │
  │   │                         Returns top 3 eligible schemes    │       │
  │   │                                                          │       │
  │   │  tts_service.py  ─────  gTTS synthesis → MP3 BytesIO    │       │
  │   │                         Auto-fallback to English TTS      │       │
  │   └──────────────────────────────────────────────────────────┘       │
  │                                                                      │
  │   data/schemes.json  ─────  12 verified Government of India schemes  │
  │   Docker + docker-compose  ─  Single command deployment              │
  └──────────────────────────────────────────────────────────────────────┘
```

&nbsp;

### Key Technical Decisions & Why They Matter

| Decision | What It Means for Citizens |
|---|---|
| **Zero external API keys** | App never goes down due to billing limits or key expiry |
| **Offline rule-based NLP** | Works in areas with poor connectivity; <200ms response time |
| **Docker single-command setup** | Any judge, kiosk, or CSC operator can run it instantly |
| **Web Speech API + gTTS fallback** | Voice works even when one audio path fails |
| **Unicode script detection** | Citizen types or speaks in any script; app self-detects language |
| **Modular Blueprint architecture** | Each module independently testable and upgradeable |

&nbsp;

### Hackathon Compliance At a Glance

```
  ┌─────────────────────────────────────────────────────────┐
  │  ✅  Code on GitHub       Public repo, zero secret keys  │
  │  ✅  YouTube Demo         End-to-end voice flow shown    │
  │  ✅  Pitch Deck           This document                  │
  │  ✅  Voice-First Core     Main task done entirely by voice│
  │  ✅  Built for India      Hindi, Telugu, Tamil, English   │
  │  ✅  Runs End-to-End      docker compose up → working app │
  └─────────────────────────────────────────────────────────┘
```

&nbsp;

---
---

&nbsp;

# SLIDE 5 — TARGET USERS & MARKET SIZE

&nbsp;

## 900 Million Eligible. Hundreds of Millions Still Unreached.

&nbsp;

### Primary User Personas

```
  ┌──────────────────────┐  ┌──────────────────────┐  ┌──────────────────────┐
  │   👨‍🌾  RAJU           │  │   👩  LAKSHMI         │  │   🔨  BHASKAR        │
  │   Marginal Farmer    │  │   Rural Widow         │  │   Carpenter          │
  │   Age 42, Karnataka  │  │   Age 54, UP          │  │   Age 35, Andhra     │
  │                      │  │                       │  │                      │
  │  Owns 2 acres paddy  │  │  Husband passed away  │  │  Family trade for    │
  │  crop destroyed by   │  │  2 children, kachha   │  │  3 generations.      │
  │  unseasonal rains.   │  │  house, BPL family.   │  │  Needs tools & loan. │
  │                      │  │                       │  │                      │
  │  Needs:              │  │  Needs:               │  │  Needs:              │
  │  PM Fasal Bima       │  │  Widow Pension        │  │  PM Vishwakarma      │
  │  PM Kisan            │  │  PM Awas Yojana       │  │  PM Mudra Yojana     │
  └──────────────────────┘  └──────────────────────┘  └──────────────────────┘

  ┌──────────────────────┐  ┌──────────────────────┐
  │   👴  GOVIND          │  │   🎓  PRIYA           │
  │   Senior Citizen     │  │   First-Gen Student   │
  │   Age 67, Bihar      │  │   Age 19, Tamil Nadu  │
  │                      │  │                       │
  │  Lives alone, BPL,   │  │  SC family, college   │
  │  no income source.   │  │  fees unaffordable.   │
  │                      │  │                       │
  │  Needs:              │  │  Needs:               │
  │  Old Age Pension     │  │  Post-Matric          │
  │  Ayushman Bharat     │  │  Scholarship          │
  └──────────────────────┘  └──────────────────────┘
```

&nbsp;

### Market Size

| Market | Description | Size |
|---|---|---|
| **TAM** — Total Addressable Market | All Indian citizens eligible for at least one welfare scheme | 900 Million+ |
| **SAM** — Serviceable Addressable Market | Smartphone/internet users who struggle with English & typing | 350 Million+ |
| **SOM** — Serviceable Obtainable Market | Rural citizens reachable via CSC kiosks in 18 months | 25 Million |

&nbsp;

---
---

&nbsp;

# SLIDE 6 — WHAT IT DEPENDS ON

&nbsp;

## Dependencies, Resilience & Graceful Degradation

&nbsp;

> **Core design principle: Every dependency has a fallback. Nothing is a single point of failure.**

&nbsp;

### Dependency Map

```
  ┌─────────────────────────────────────────────────────────────────────┐
  │                                                                     │
  │  SPEECH-TO-TEXT (STT)                                               │
  │  ──────────────────────────────────────────────────────────────     │
  │  Primary   →  Web Speech API (webkitSpeechRecognition)              │
  │               In-browser, zero latency, free                        │
  │  Upgrade   →  Bhashini API / Whisper (plug-and-play swap)           │
  │               For noisy rural environments & low-end microphones    │
  │                                                                     │
  │  NLP & ENTITY EXTRACTION                                            │
  │  ──────────────────────────────────────────────────────────────     │
  │  Primary   →  Custom Offline Deterministic Engine (nlp_engine.py)   │
  │               1,200+ Indic vocabulary entries, runs on CPU only     │
  │  No fallback needed — this module has ZERO external dependencies    │
  │                                                                     │
  │  TEXT-TO-SPEECH (TTS)                                               │
  │  ──────────────────────────────────────────────────────────────     │
  │  Primary   →  gTTS (Google Text-to-Speech, free tier)               │
  │               Authentic regional Indic accent audio                 │
  │  Fallback  →  Web Speech API SpeechSynthesis (browser-native)       │
  │               Auto-activates if gTTS fails or internet is slow      │
  │                                                                     │
  │  SCHEME DATA                                                        │
  │  ──────────────────────────────────────────────────────────────     │
  │  Source    →  data/schemes.json — 12 verified GOI schemes           │
  │               Sourced from myscheme.gov.in & official portals       │
  │  No API    →  Entirely local, loads in <50ms on any hardware        │
  │                                                                     │
  └─────────────────────────────────────────────────────────────────────┘
```

&nbsp;

### What Happens When Things Go Wrong?

| Scenario | What VoiceScheme Does |
|---|---|
| Internet connectivity drops | NLP & matching still work; scheme cards still render |
| gTTS audio fails | Automatically falls back to browser SpeechSynthesis in <1s |
| Speech recognition unsupported (old browser) | Citizen can type query or use one-tap sample chips |
| New scheme added to government | Update one JSON file — no code changes required |
| Scaled to 10,000 users | Stateless Flask app; horizontally scalable behind any reverse proxy |

&nbsp;

---
---

&nbsp;

# SLIDE 7 — LAUNCH PLAN

&nbsp;

## From Hackathon Prototype to National Deployment — 3 Phases

&nbsp;

```
  ════════════════════════════════════════════════════════════════
   PHASE 1 — KIOSK DEPLOYMENT          Months 1 – 3
  ════════════════════════════════════════════════════════════════

   WHERE     →  500+ Common Service Centres (CSCs) & Gram
                Panchayat offices across Andhra Pradesh,
                Telangana, and Uttar Pradesh

   HOW       →  VoiceScheme runs as a browser bookmark on
                the kiosk PC. Village Level Entrepreneur (VLE)
                taps mic once; citizen speaks; cards printed or
                shown on screen.

   GOAL      →  50,000 guided scheme discoveries in 90 days
                Partner with 3 state CSC divisions

  ════════════════════════════════════════════════════════════════
   PHASE 2 — WHATSAPP VOICE BOT        Months 4 – 6
  ════════════════════════════════════════════════════════════════

   WHERE     →  WhatsApp — 500 million active Indian users

   HOW       →  Citizen sends a 10-second voice note describing
                their situation. VoiceScheme replies with a voice
                note listing top 3 eligible schemes + documents.
                Integration via Twilio / Gupshup WhatsApp API.

   GOAL      →  Reach citizens without kiosk access;
                target 500,000 monthly active users

  ════════════════════════════════════════════════════════════════
   PHASE 3 — TOLL-FREE IVR VOICE LINE  Months 7 – 12
  ════════════════════════════════════════════════════════════════

   WHERE     →  Feature phones (JioBharat / 2G / basic phones)
                250 million users with no smartphone

   HOW       →  Citizen dials a free 1800-xxx number. Speaks
                their query over a standard phone call. Hears
                scheme eligibility details read back by IVR.
                No internet, no app, no smartphone required.

   GOAL      →  Bridge the last mile — reach India's most
                digitally excluded citizens entirely by voice
  ════════════════════════════════════════════════════════════════
```

&nbsp;

---
---

&nbsp;

# SLIDE 8 — IMPACT & SUCCESS METRICS

&nbsp;

## Measuring What Actually Matters — Lives Changed, Not Just Clicks

&nbsp;

### North Star Metric

> **Number of citizens who successfully enrolled in a welfare scheme without paying
> a bribe or agent fee — guided entirely by VoiceScheme.**

&nbsp;

### Year 1 Targets

```
  ┌────────────────────────────────────────────────────────────────────┐
  │                                                                    │
  │   👥  1 Million citizens guided to their eligible schemes          │
  │                                                                    │
  │   💰  ₹200+ Crores in legitimate DBT welfare benefits unlocked     │
  │                                                                    │
  │   ⏱️  Average discovery time reduced from 3 hours → 45 seconds    │
  │                                                                    │
  │   🏘️  500 Gram Panchayats and CSC kiosks onboarded                │
  │                                                                    │
  │   🗣️  4 languages → expanding to 8 (Marathi, Kannada, Bengali,    │
  │       Gujarati) in Q3                                              │
  │                                                                    │
  └────────────────────────────────────────────────────────────────────┘
```

&nbsp;

### Secondary Metrics Tracked

| Metric | Why It Matters |
|---|---|
| Scheme match accuracy rate | Ensures citizens get correct, not generic, results |
| Audio response completion rate | Measures whether citizens listen all the way through |
| Return sessions per user | Indicates trust and re-use |
| Agent/middleman fee savings per user | Directly measures corruption elimination |
| Language distribution of queries | Guides vocabulary expansion priorities |

&nbsp;

---
---

&nbsp;

# SLIDE 9 — THE 12 VERIFIED SCHEMES

&nbsp;

## Every Scheme Sourced from Official Government Portals

&nbsp;

| # | Scheme Name | Category | Key Benefit | Official Portal |
|---|---|---|---|---|
| 1 | PM Kisan Samman Nidhi | Agriculture | ₹6,000/year direct bank transfer | pmkisan.gov.in |
| 2 | PM Fasal Bima Yojana | Crop Insurance | 100% crop loss compensation | pmfby.gov.in |
| 3 | Ayushman Bharat PM-JAY | Healthcare | ₹5,00,000 free hospital cover/year | pmjay.gov.in |
| 4 | PM Awas Yojana – Gramin | Housing | ₹1,20,000 grant for pucca house | pmayg.nic.in |
| 5 | PM Ujjwala Yojana | Women & Welfare | Free LPG connection + cylinder | pmujjwalayojana.com |
| 6 | PM Vishwakarma Scheme | Livelihood | ₹15,000 toolkit + ₹3L loan @ 5% | pmvishwakarma.gov.in |
| 7 | PM Mudra Yojana | Small Business | ₹50K–₹10L collateral-free loan | mudra.org.in |
| 8 | MGNREGA | Rural Employment | 100 days guaranteed wage work | nrega.nic.in |
| 9 | Indira Gandhi Widow Pension | Social Security | ₹1,000–₹3,000/month pension | nsap.nic.in |
| 10 | National Old Age Pension | Social Security | ₹1,000–₹3,250/month pension | nsap.nic.in |
| 11 | Post-Matric Scholarship | Education | 100% tuition + ₹15,000/year | scholarships.gov.in |
| 12 | Sukanya Samriddhi Yojana | Girl Child | 8.2% interest savings account | nsiindia.gov.in |

&nbsp;

---
---

&nbsp;

# SLIDE 10 — CLOSING STATEMENT

&nbsp;

## Why VoiceScheme. Why Now.

&nbsp;

> India's welfare system has never been more funded or more ambitious.
> The gap is not money — it is **access**.
>
> The citizen who needs Ayushman Bharat the most is the one who cannot
> spell it. The farmer who deserves PM Fasal Bima is the one who cannot
> navigate a dropdown menu.
>
> VoiceScheme closes that gap with the most universal interface ever built —
> **the human voice**.

&nbsp;

```
  ┌────────────────────────────────────────────────────────────────────┐
  │                                                                    │
  │   Before VoiceScheme          After VoiceScheme                   │
  │   ─────────────────           ────────────────                    │
  │   3 hours of travel     →     45 seconds                          │
  │   ₹500 agent fee        →     ₹0                                  │
  │   Wrong scheme advised  →     Verified, ranked match              │
  │   English form          →     Native language voice               │
  │   Excluded              →     Empowered                           │
  │                                                                    │
  └────────────────────────────────────────────────────────────────────┘
```

&nbsp;

### Project Details

| | |
|---|---|
| **Project Name** | VoiceScheme (Doom-VoiceScheme) |
| **Author** | Roopa Sree |
| **GitHub** | github.com/[your-username]/Doom-VoiceScheme |
| **Stack** | Python · Flask · gTTS · Web Speech API · Tailwind CSS · Docker |
| **Secret Keys Required** | Zero |
| **Languages Supported** | Hindi · Telugu · Tamil · English |
| **Schemes Covered** | 12 verified Government of India programmes |
| **Start Command** | `docker compose up` |

&nbsp;

> *"Technology that speaks to everyone — not just those who can type."*
>
> **Thank you — Scaler × Wispr Flow — for the opportunity to Build for Bharat.**

---
---

&nbsp;

<!--
════════════════════════════════════════════════════════════
  HOW TO USE THIS DOCUMENT IN CANVA / GOOGLE SLIDES
════════════════════════════════════════════════════════════

  RECOMMENDED SLIDE DESIGN SETTINGS:
  ─────────────────────────────────────────────────────────
  • Background colour  →  #0f172a  (dark navy, matches app)
  • Primary accent     →  #f97316  (saffron orange)
  • Secondary accent   →  #10b981  (emerald green)
  • Text colour        →  #f1f5f9  (slate white)
  • Font (headings)    →  Plus Jakarta Sans, Bold, 32–40pt
  • Font (body)        →  Plus Jakarta Sans, Regular, 16–20pt
  • Font (Hindi text)  →  Noto Sans Devanagari
  • Font (Telugu text) →  Noto Sans Telugu

  SLIDE COUNT & MAPPING:
  ─────────────────────────────────────────────────────────
  Slide  1  →  Title slide (Slide 0 above — project name)
  Slide  2  →  SLIDE 1 — The Problem
  Slide  3  →  SLIDE 2 — The Solution
  Slide  4  →  SLIDE 3 — Product Walkthrough
  Slide  5  →  SLIDE 4 — Technology Architecture
  Slide  6  →  SLIDE 5 — Target Users & Market Size
  Slide  7  →  SLIDE 6 — Dependencies
  Slide  8  →  SLIDE 7 — Launch Plan
  Slide  9  →  SLIDE 8 — Impact & Metrics
  Slide 10  →  SLIDE 9 — The 12 Schemes
  Slide 11  →  SLIDE 10 — Closing Statement

  EXPORT:
  ─────────────────────────────────────────────────────────
  Export as PDF from Canva or Google Slides.
  File name: VoiceScheme_PitchDeck_RoopaSree.pdf
════════════════════════════════════════════════════════════
-->
