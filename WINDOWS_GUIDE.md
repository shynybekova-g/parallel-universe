# Parallel Universe — Interactive MPI Learning & Research Laboratory

Қазақша интерфейсті, интернетсіз жұмыс істейтін MPI зертханасы. Негізгі дереккөз: М. Э. Абрамян, *Практикум по параллельному программированию с использованием технологии MPI*, 2011, §1–5 және 6-қосымша. 6-модуль — қосымша қолданбалы бөлім; «СӨЖ2 тапсырмасы» материалындағы 1000 элементті массив қосындысы және 1/2/4/8 процесс өнімділігі енгізілді.

## 1. Бірден іске қосу (интернетсіз)

1. ZIP архивін толық шығарыңыз (Extract All). Мысалы, `C:\ParallelUniverse`.
2. `OPEN_OFFLINE.html` файлын Chrome немесе Edge арқылы ашыңыз. Бұл — барлық CSS, JS, каталог және оқу деректерін қамтитын бір автономды HTML. Немесе `web/index.html` файлын ашыңыз.
3. **MPIBegin каталогы → модуль → нұсқа**. «Интерактив» белгісі бар есепті ашыңыз. Бастапқы сандарды өзгертіп **Есептеу** басыңыз. Код және нәтиже жаңарады. **Сақтау** жұмыс тарихына жазылады.

Офлайн режимде теория, симуляция, код генерациясы, анықтамалық, тесттер, көмекші, профильдер және PDF-ті браузерден басып шығару, JSON, CSV, TXT жұмыс істейді. Нақты MPI орындау мен DOCX/ZIP есеп экспорты үшін сервер қажет. Браузерде сақтау адреске тәуелді: file:// және localhost арасында профильді JSON export/import арқылы көшіріңіз.

## 2. Windows 10/11: нақты орындау

1. Python 3.10+ орнатыңыз. Python PATH-та болуы керек. Python 3.12/3.13 ұсынылады, қолжетімді wheel нұсқасына байланысты.
2. MS-MPI Runtime және SDK орнатыңыз. Microsoft Download Center: https://www.microsoft.com/en-us/download/details.aspx?id=100593 . Runtime және SDK — екі бөлек компонент.
3. Code::Blocks MinGW орнатылғанын тексеріңіз. `g++ -dumpmachine` (x86_64 → SDK x64; i686 → SDK x86). Әдепкі CodeBlocks/MinGW/bin және PATH автоматты ізделеді.
4. Бір рет `SETUP_WINDOWS.bat` іске қосыңыз. Python `.venv` жасайды және `mpi4py`, `python-docx` орнатады. Бұл кезеңде интернет керек. MPI runtime/SDK, PT4 және компиляторды автоматты жүктемейді немесе әкімші атынан өзгертпейді.
5. `CHECK_ENVIRONMENT.bat` арқылы нақты ортаны тексеріңіз: Python, g++, compiler target, mpiexec, SDK mpi.h, msmpi.lib, mpi4py, PT4 каталогы. Бұл тек табылған компоненттерді көрсетеді; нақты компиляция мен runtime үйлесімділігі Run кезінде тексеріледі.
6. `START_WINDOWS.bat` екі рет шертіп ашыңыз. Сервер 127.0.0.1:8765 адресін іске қосып, браузерді ашады. Қара CMD терезесін жұмыс барысында жаппаңыз. Егер порт бос болмаса, ескі серверді STOP арқылы жабыңыз.
7. Тапсырма → C++ немесе Python → **Нақты Run**. Сервер бекітілген алгоритм шаблонын тексерілген сандық деректермен қалыптастырып, `mpiexec -n K ...` іске қосады. stdout/stderr және модельмен салыстыру көрсетіледі.
8. Stop ағымдағы жұмысты тоқтатуға сұраныс жібереді. `STOP_WINDOWS.bat` серверді жабады.

VS Code: File → Open Folder → `ParallelUniverse`. Terminal → Run Task → `Parallel Universe: Start`. Балама команда: `python backend/server.py` (немесе `.venv\Scripts\python.exe backend\server.py`).

### MinGW / MS-MPI

Windows compiler/linker қолжетімділігі тек сол компьютерде расталады. Сервер `g++ -std=c++17 -O2 -I <SDK Include> program.cpp <SDK Lib/x64/msmpi.lib> -o program.exe` қолданып көреді; SAL guard кодта бар. Егер MinGW импорттық `.lib` нұсқасын линктей алмаса, MPI SDK/компилятор комбинациясын реттеңіз. Қате терминалда көрсетіледі. Python-ды бөлек орындауға болады. PATH өзгерсе CMD-ні қайта ашыңыз.

### PT4 / Code::Blocks

Ресми сайт: https://ptaskbook.com/en/download.php ; PT for MPI-2: https://ptaskbook.com/en/ptformpi2/index.php . PT4Mini 4.26 және PT for MPI-2 сәйкес нұсқасын автор нұсқаулығына сай таңдаңыз. Ескі PT for MPI/MPICH DLL және MS-MPI DLL араластырылмайды.

PT4Panel → Load (F3) → Task (мысалы, MPIBegin3) → Catalog `C:\PT4Work` → Code::Blocks C++. Генерацияланған `ptprj.cbp` ашыңыз. Сайттағы PT4 қойындысынан толық Solve кодын көшіріңіз. PT4 өзі MPI_Init/MPI_Finalize басқарады. PT4 коды сайттағы қолмен енгізілген сандарды емес, PT4 тест деректерін `pt >> ...` арқылы оқиды. Build and Run; ресми тест нәтижесін PT4-те тексеріңіз. Сайт ресми 5/5 белгісін автоматты қоймайды. Есепке пайдаланушы нақты PT4 скриншотын тіркей алады.

## 3. Қамту

100 ресми шарт, бес модульдің әрқайсысында 24 нұсқа (120 нұсқа тізімі). 36 басым тапсырманың әрқайсысында симуляция, C++ MPI, Python mpi4py, PT4 Solve генераторы бар:

| Модуль | Нұсқа | Іске асырылған тапсырмалар |
|---|---:|---|
| 1 | 14 | 3, 5 |
| 2 | 21 | 7, 13, 15, 18, 23, 24, 26, 28 |
| 3 | 5 | 48, 51, 53, 57, 60, 61, 64, 66, 70 |
| 4 | 6 | 31, 36, 38, 42, 43, 47, 71, 74, 76, 78, 80 |
| 5 | 12 | 84, 86, 91, 94, 96, 98 |
| 6 | Қосымша | SUM, DOT, MAX; жеке 1000-элементтік Scatterv/Reduce benchmark |

Басқа 64 MPIBegin есептерінде ресми шарт пен нұсқаға сәйкестік бар, шешімдер мен симуляция әзірленбеген. Бос шаблондар немесе басқа есептің алгоритмі көшіріліп қойылмаған. Әр жұмыс сақталғанда симуляция күйі нақты белгіленеді. `examples/` ішінде әр іске асырылған есеп үшін бастапқы деректердің мысалы, күтілетін нәтиже және үш тіл/ортаға арналған кодтар бар (қосымша есептерде PT4 нөмірі жоқ).

## 4. Архитектура

```
Browser: HTML/CSS/JavaScript (no CDN)
  ├── catalog.js     100 tasks + variants
  ├── knowledge.js   modules, 120 questions, reference, diagnostics
  ├── engine.js      parameter validation + deterministic simulation
  ├── generator.js   independent C++ / Python / PT4 templates
  ├── visual.js      Canvas perspective projection, camera, packet timeline
  └── app.js         UI, profile LocalStorage, reports, HTTP client
                         │ localhost HTTP, token
  backend/server.py ─────┼── validation.py + fixed templates.json
                         ├── subprocess: g++ / mpic++ / mpiexec / Python
                         ├── benchmark.py (native) + benchmark.cpp (export)
                         └── reports.py: DOCX / ZIP
```

Тәуелділіктер: негізгі браузерде ешқандай npm package/CDN жоқ. Сервер Python стандарт кітапханасымен жұмыс істейді; optional `mpi4py` және `python-docx` requirements.txt ішінде. Node тек әзірлеуші тестін іске қосуға қажет. `architecture.svg` — архитектура схемасы.

### Қауіпсіздік және шектеулер

Сервер тек loopback адреске байланады; Host/Origin және сессиялық токен POST үшін тексеріледі. Қолмен жазылған кодты backend ешқашан орындамайды; сервер өзіндегі өзгермейтін шаблондарды ғана құрастырады, деректердің сандық типі мен құрылымын тексереді. `subprocess` shell=False, жеке уақытша каталог, 25 с орындау, 30 с компиляция/benchmark шақыруы, бір уақытта бір job, көлем шектеуі, Windows taskkill /T /F немесе POSIX process group. Бұл толық OS sandbox емес; компьютер иесінің құқықтарымен жұмыс істейтін сенімді шаблондар. Әкімші құқықтары қажет емес. Қолмен жазылған кодты өз ортаңызда тексеріп іске қосыңыз. Жүйе файлдарын кездейсоқ DLL-мен алмастырмаңыз.

3D визуализация — Canvas-та нақты үш координаттан перспективалық проекция; MPI алгоритмінің логикалық trace-і. Реал MPI ішкі желілік маршруты мен уақытын өлшемейді. Custom graph — түйін орналасуы мен байланыстар конструкторы; өз бетімен кез келген графты кодқа аудармайды. Тест банкі — 120 авторлық бір дұрыс жауапты сұрақ; оқу/практика/уақытты емтихан режимдері бар. Редактор — жол нөмірлі textarea, автошегініс, іздеу, жүктеу, қойындылар, толық экран; Monaco, толық syntax highlighting және көпфайлды компиляция жоқ. Негізгі UI қазақша; RU/EN толық интерфейс аудармасы қосылмаған. 6-модульде үш интерактивті алгоритм және жеке нақты benchmark бар; матрица көбейту, Monte Carlo, сұрыптау жеке интерактивті есеп ретінде әзірленбеген. Native өлшеу Python mpi4py арқылы; C++ benchmark коды жеке экспортталады. Communication overhead жеке өлшенбейді. Профиль LocalStorage арқылы, SQLite қолданылмайды. Word мазмұнын Word-та Ctrl+A, F9 арқылы жаңартыңыз. PDF — браузер print/save as PDF; тәуелсіз PDF генераторы жоқ. Жұмыс тарихы соңғы 25 жазбаны сақтайды; браузер квотасы шектеулі, профильді JSON экспорттап отырыңыз. Импортта сырттан келген native/PT4 дәлелдер қайта расталмайды; импортталған есептер қайта симуляцияланады.

## 5. Тестілеу

`TEST_RESULTS.md` — осы ортадағы нақты орындалған тексерістер. Қайта іске қосу:

```
node tests/engine.test.js
python tests/backend_test.py
python -m compileall -q examples backend
```

Chromium/Playwright орнатылған әзірлеуші ортада `python tests/browser_test.py` (қосымша тәуелділік). Тест статикалық HTML-ді DOM ішіне жүктейді, сақтау үшін тесттік in-memory localStorage алмастырғышын қолданады; нақты URL арқылы Windows-та браузер тесті жүргізілмеген. `mpiexec` және PT4 жоқ ортада native орындау, MPI ABI және ресми PT4 checker тексерілмеді. Ешбір өнімділік уақыты қолдан жасалмаған.

## 6. Дереккөздер

- Абрамян М. Э. Практикум по параллельному программированию с использованием технологии MPI. Ростов-на-Дону, 2011. Пайдаланушының оқу файлы, қосымша 6 және 24 нұсқа кестелері.
- «СӨЖ2 тапсырмасы.docx», пайдаланушының оқу материалы: MPI массив қосындысы және өнімділік.
- MPI Forum: https://www.mpi-forum.org/docs/
- Microsoft MPI: https://learn.microsoft.com/en-us/message-passing-interface/microsoft-mpi
- mpi4py: https://mpi4py.readthedocs.io/en/stable/
- Programming Taskbook: https://ptaskbook.com/en/download.php


## Жаңартылған нұсқа: оқытушыға жіберу және Windows C++

Оқытушыға `OPEN_OFFLINE.html` файлын жіберіңіз. Орнату және баптау бөлімдері сайт навигациясынан алынды; нұсқаулық осы файлда ғана сақталған. Автономды Run — таңдалған есептің математикалық симуляциясы, нақты MPI орындауы емес.

Егер Python орындалып, C++ орындалмаса, `CHECK_ENVIRONMENT.bat` жүргізіңіз. `g++`, `Compiler target`, `mpi.h`, `msmpi.lib` мәндерін тексеріңіз. CMD ішінде:

```bat
where g++
where /r "C:\Program Files" g++.exe
where /r "C:\Program Files (x86)" g++.exe
dir "C:\Program Files (x86)\Microsoft SDKs\MPI\Lib\x64\msmpi.lib"
dir "C:\Program Files (x86)\Microsoft SDKs\MPI\Lib\x86\msmpi.lib"
```

Егер компилятор PATH-та болмаса, `LOCAL_ENV_EXAMPLE.bat` файлын `LOCAL_ENV.bat` деп көшіріп, `rem set "PU_GXX=..."` жолындағы `rem` сөзін алып, нақты табылған g++.exe жолын жазыңыз. x86_64 компиляторға x64 кітапханасы, i686 компиляторға x86 кітапханасы керек. Егер SDK кітапханасы шынымен жоқ болса, Microsoft MPI SDK қайта орнату қажет; runtime ғана жеткіліксіз. Содан кейін серверді тоқтатып, `START_WINDOWS.bat` арқылы қайта ашыңыз.
