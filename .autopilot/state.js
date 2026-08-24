window.STATE =
{
  "slug": "dino-shell",
  "dir": "2026-08-24-dino-shell--wip",
  "title": "Анимированная оболочка портфолио с динозавром Васей",
  "mode": "semi",
  "depth": "normal",
  "polish": null,
  "tier": "T2",
  "briefFile": "2026-08-24-brief.md",
  "memoryFile": "CLAUDE.md",
  "skillDir": "/Users/borodasergeich/.claude/skills/autopilot",
  "startedAt": "2026-08-24T23:45:43+07:00",
  "updatedAt": "2026-08-25T00:35:00+00:00",
  "finishedAt": null,
  "stages": [
    {
      "id": "preflight",
      "status": "done",
      "startedAt": "2026-08-24T23:45:43+07:00",
      "finishedAt": "2026-08-24T23:48:30+07:00"
    },
    {
      "id": "manifest",
      "status": "done",
      "startedAt": "2026-08-24T23:48:30+07:00",
      "finishedAt": "2026-08-24T23:51:13+07:00"
    },
    {
      "id": "briefing",
      "status": "done",
      "startedAt": "2026-08-24T23:51:13+07:00",
      "finishedAt": "2026-08-25T00:02:53+07:00"
    },
    {
      "id": "spec",
      "status": "done",
      "startedAt": "2026-08-25T00:02:53+07:00",
      "finishedAt": "2026-08-25T00:02:53+07:00"
    },
    {
      "id": "plan",
      "status": "done",
      "startedAt": "2026-08-25T00:02:53+07:00",
      "finishedAt": "2026-08-25T00:07:23+07:00"
    },
    {
      "id": "build",
      "status": "active",
      "startedAt": "2026-08-25T00:07:23+07:00"
    },
    {
      "id": "review",
      "status": "pending"
    },
    {
      "id": "final",
      "status": "pending"
    }
  ],
  "requirements": {
    "total": 38,
    "done": 4,
    "inTicket": 38,
    "inSpec": 38,
    "placeholder": 0,
    "deferred": 0,
    "dropped": 0
  },
  "tickets": [
    {
      "id": "01",
      "title": "Ассеты Васи в вебе: WebP 512px",
      "requirements": [
        "R22",
        "A01",
        "R28",
        "R30"
      ],
      "blockedBy": [],
      "wave": 1,
      "zone": [
        "docs/dino/"
      ],
      "status": "done",
      "retries": 0,
      "repairs": 0,
      "handoffs": 0,
      "startedAt": "2026-08-25T00:09:23+07:00",
      "finishedAt": "2026-08-25T00:18:25+07:00",
      "commit": "7123f3b",
      "tests": "численная проверка силуэтов: max err 1.1px"
    },
    {
      "id": "02",
      "title": "Новая оболочка: палитра, тексты, структура",
      "requirements": [
        "R01",
        "R02",
        "R04",
        "R05",
        "R23",
        "R24",
        "R25",
        "R32",
        "R33",
        "R34",
        "R35",
        "R36i",
        "R06",
        "R37i"
      ],
      "blockedBy": [],
      "wave": 1,
      "zone": [
        "docs/index.html"
      ],
      "status": "done",
      "retries": 0,
      "handoffs": 0,
      "startedAt": "2026-08-25T00:09:23+07:00",
      "commit": "6d2276c",
      "finishedAt": "2026-08-25T00:35:00+00:00"
    },
    {
      "id": "03",
      "title": "Вася: движение, поедание, рост пуза",
      "requirements": [
        "R03",
        "R09",
        "R10",
        "R11",
        "R12",
        "R13",
        "R14",
        "R15",
        "R16",
        "R17",
        "R18",
        "R19",
        "R20",
        "R22",
        "R27",
        "R28",
        "R31",
        "R38i"
      ],
      "blockedBy": [
        "01",
        "02"
      ],
      "wave": 2,
      "zone": [
        "docs/index.html"
      ],
      "status": "pending",
      "retries": 0,
      "repairs": 0,
      "handoffs": 0
    },
    {
      "id": "04",
      "title": "Телефон и слабые устройства",
      "requirements": [
        "R26",
        "A02",
        "A06",
        "R22"
      ],
      "blockedBy": [
        "03"
      ],
      "wave": 3,
      "zone": [
        "docs/index.html"
      ],
      "status": "pending",
      "retries": 0,
      "repairs": 0,
      "handoffs": 0
    }
  ],
  "singlePass": null,
  "tests": null,
  "debt": {
    "placeholders": [],
    "assumptions": [],
    "emptyEnv": []
  },
  "additions": [],
  "coverage": {
    "findings": 9,
    "note": "G2: не было палитры HEX, цикла ходьбы, 3 из 4 приёмов анимации, раскладки кадров, z-index, тона, тени, правила общего холста, запуска 5-го виджета — всё дописано в спеку"
  },
  "concerns": [
    {
      "ticket": "02",
      "axis": "craft",
      "finding": "box-shadow-паттерн теней (Npx Npx 0 var(--color)) повторён буквально в ~8 селекторах вместо общего класса; nth-child(1..6) для цвета тени карточек услуг вместо nth-child(3n+1/2/3)",
      "blocking": false
    }
  ],
  "reviewers": {
    "manifestSpec": "a30d53559449decfe",
    "craft": "a7eb2de91e99a1022"
  },
  "blind": null
}
