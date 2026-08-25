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
  "updatedAt": "2026-08-25T16:10:00+00:00",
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
    "total": 41,
    "done": 4,
    "inTicket": 41,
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
      "status": "done",
      "retries": 0,
      "repairs": 0,
      "handoffs": 0,
      "startedAt": "2026-08-25T00:40:00+00:00",
      "commit": "d63d739",
      "finishedAt": "2026-08-25T01:15:00+00:00"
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
      "status": "done",
      "retries": 0,
      "repairs": 0,
      "handoffs": 0,
      "startedAt": "2026-08-25T01:18:00+00:00",
      "commit": "9f38443",
      "finishedAt": "2026-08-25T01:55:00+00:00"
    },
    {
      "id": "05",
      "title": "Визуальный язык: цвет на фон, чёрный в текст",
      "status": "done",
      "startedAt": "2026-08-25T02:30:00+00:00",
      "wave": 4,
      "blockedBy": [
        "04"
      ],
      "commit": "c2bca41",
      "finishedAt": "2026-08-25T09:30:00+00:00",
      "repairs": 3
    },
    {
      "id": "06",
      "title": "Демо: один виджет за раз, снизу вверх",
      "status": "done",
      "wave": 5,
      "blockedBy": [
        "05"
      ],
      "startedAt": "2026-08-25T09:30:00+00:00",
      "commit": "78a4d3a",
      "finishedAt": "2026-08-25T10:20:00+00:00",
      "repairs": 2
    },
    {
      "id": "07",
      "title": "Ритм прокрутки, плотность, декор",
      "status": "done",
      "commit": "d09795d",
      "startedAt": "2026-08-25T14:30:00+00:00",
      "finishedAt": "2026-08-25T14:30:00+00:00",
      "wave": 6,
      "repairs": 1
    },
    {
      "id": "08",
      "title": "Мобильная анимация: траектория и поедание",
      "status": "done",
      "startedAt": "2026-08-25T14:30:00+00:00",
      "wave": 7,
      "blockedBy": [
        "07"
      ],
      "commit": "9e26b4e",
      "finishedAt": "2026-08-25T16:10:00+00:00"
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
    },
    {
      "ticket": "03",
      "note": "Визуальная плавность анимации не подтверждена скриншотами — headless-браузер отдаёт document.hidden=true независимо от активности вкладки, requestAnimationFrame не тикает. Логика проверена окольными путями (без rAF, точные координаты). Нужен один ручной визуальный проход в обычном браузере перед публикацией."
    },
    {
      "ticket": "03",
      "note": "Craft: playEntrance() дублирует тот же rAF+easing цикл, что уже есть в place() — стоило звать place() дважды, а не переизобретать интерполяцию (docs/index.html:892-911)."
    },
    {
      "ticket": "03",
      "note": "Craft: позиция Васи хранится в трёх местах сразу (dinoAt, feast.current, DOM-transform) без единой точки правды — риск рассинхрона при добавлении новой точки перемещения (docs/index.html:875,884,897,904)."
    },
    {
      "ticket": "03",
      "note": "Craft: dino/feast/scrollstage — модули-замыкания с приватным состоянием, а склейка (dinoAt, entranceDone, lastZone, heroPark) — голые глобальные let без той же инкапсуляции (docs/index.html:870,888-891)."
    },
    {
      "ticket": "03",
      "note": "Spec: feast выставляет наружу setCurrent(t), которого нет в границе модуля из interfaces.md (там только feed()/progress()) — утечка внутреннего состояния (docs/index.html:759,841,875,884,897,904)."
    },
    {
      "ticket": "03",
      "note": "Spec: смена спрайта на новую стадию брюха вызывается в finish() после overshoot-перелёта, а раскадровка требует смены в момент хруста (docs/index.html:797-836)."
    },
    {
      "ticket": "04",
      "note": "Craft: порог 820px зашит буквалом в двух местах (isSimpleMode() и narrow) вместо одной константы — синхронизировать вручную при будущей правке (docs/index.html:915)."
    },
    {
      "ticket": "04",
      "note": "Craft: narrow/simple вычисляются один раз при initDino() и не пересчитываются при resize/повороте экрана без перезагрузки — то же допущение, что было у simple и до этого таска."
    },
    {
      "ticket": "04",
      "note": "Найдено исполнителем, вне рамок тикета: в полосе ~820-907px десктопная парковка (heroPark.x) местами перекрывает текст hero — фиксированные пиксельные формулы у границы порога. Нужен отдельный тикет."
    },
    {
      "ticket": "05",
      "note": "Craft: порог 820 размножился до шести мест (4 литерала в JS + 2 медиазапроса) — нужна одна константа/isNarrow()."
    },
    {
      "ticket": "05",
      "note": "Craft: mobileSlot() масштаб sc=Math.min(...,(seam.h-12)/DINO_BOX) без нижней границы — при узком шве даёт ноль/отрицательный масштаб. Сейчас не срабатывает (seam.h=123), но риск есть."
    },
    {
      "ticket": "05",
      "note": "Craft: mobileSeam() заново меряет #demo, хотя scrollstage.onProgress уже отдаёт demoRect в тот же колбэк (Reinvention)."
    },
    {
      "ticket": "05",
      "note": "Craft: комментарий на строке 98 ссылается на несуществующую функцию textColumn (реальная — colEdges) и утверждает правило, которого код не соблюдает."
    },
    {
      "ticket": "05",
      "note": "Craft: двойной font-size в блоке footer (13.5px мёртв); хексы #EAFFD0/#0B0D0A литералами при наличии токенов --text/--bg."
    },
    {
      "ticket": "05",
      "note": "Craft: имена в mobileSlot (s, sc, h, y0, y1, c0, c1, yc) и параметр dinoFit(...,emphasis) вместо maxScale — самое сложное место читается только по комментариям."
    },
    {
      "ticket": "06",
      "note": "Виджет, съеденный при прокрутке вниз, при прокрутке назад снова показывается на своём плато (пузо не откатывается). Так ведёт себя любая scroll-driven сцена; отдельного вида «съеден навсегда» в тикете нет."
    },
    {
      "ticket": "06",
      "note": "#demo переведён с overflow:hidden на overflow:clip (hidden убивал sticky) — требует Safari 16+."
    },
    {
      "ticket": "06",
      "note": "Вне кода сайта: живой чат на «Сколько стоит доставка?» ответил эскалацией «Уточню у менеджера» вместо ответа из базы знаний. Похоже на поведение воркфлоу n8n — проверить отдельно."
    },
    {
      "ticket": "06",
      "note": "На мобильном (полосы-резерва больше нет) Вася на проезде между стартом и финишем проходит над текстом секций. Прямое следствие требования R44 «во весь экран без полосы»; в обеих парковках на буквы не наезжает."
    },
    {
      "ticket": "07",
      "note": "Плато ввода ужалось ради ускорения: если ответ n8n придёт, когда человек уже листает дальше, карточка уедет. По замеру ввод доступен 632px из 852px видимости (74%) — риск умеренный, но проверить живым использованием."
    }
  ],
  "reviewers": {
    "manifestSpec": "a30d53559449decfe",
    "craft": "a7eb2de91e99a1022"
  },
  "blind": null
}
