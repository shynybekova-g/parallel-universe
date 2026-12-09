/* Offline study bank: original explanatory questions, not official PT4 tests. */
const MODULES=[
['Параллель бағдарламаларды орындау','Ранг, процесс, SPMD, MPI ортасы','Бірдей бағдарлама бірнеше жеке адрес кеңістігінде орындалады. Ранг 0 — негізгі процесс деген келісім ғана; барлық рангтер тең құқықты. MPI_Init ортаны бастайды, MPI_Finalize аяқтайды. PT4 бұл екі қадамды өзі орындайды.','MPI_Init → MPI_Comm_size → MPI_Comm_rank → жергілікті есеп → MPI_Finalize'],
['Хабар алмасу','Point-to-point, tag, blocking / non-blocking','Әр хабарлама коммуникатор, жіберуші, қабылдаушы және tag арқылы сәйкестендіріледі. Blocking Send аяқталғанда жіберу буферін қайта пайдалануға болады, бірақ қабылдаушы өңдеді деген сөз емес. Isend/Irecv сұраныстары Wait/Test арқылы аяқталады.','Жіберу буфері → MPI_Send → байланыс → MPI_Recv → қабылдау буфері'],
['Редукция және деректер типтері','Reduce, Allreduce, Scan, Pack','Редукция бірнеше процестің бір типті мәндерін ассоциативті амалмен біріктіреді. Derived datatype аралас немесе үзік орналасқан деректерді сипаттайды. Типті commit жасап, қолданған соң free жасау керек. Pack/Unpack позицияны байт бойынша жылжытады.','Жергілікті деректер → элементтік амал → нәтиже → root немесе барлық ранг'],
['Ұжымдық операциялар және коммуникаторлар','Bcast, Scatter, Gather, Alltoall, Group','Коллективтік шақыруларға коммуникатордың барлық мүшесі сәйкес ретпен қатысады. Scatter деректі бөледі, Gather біріктіреді. v-нұсқаларында count және displacement массивтері қажет. Жаңа коммуникатордың рангтері бастапқы рангтерден өзгеруі мүмкін.','Коммуникатор → деректерді бөлу → ұжымдық операция → нәтижені жинау'],
['Виртуалды топологиялар','Cart, Graph, Grid, Ring','Виртуалды топология физикалық желіні өзгертпейді; ол процестер арасындағы логикалық көршілікті сипаттайды. Декарт торында координаттар мен периодтылық қолданылады. Graph топологиясы көршілер тізімі арқылы анықталады.','Өлшемдер → MPI_Cart_create / MPI_Graph_create → көрші → хабар алмасу'],
['Қолданбалы алгоритмдер','Қосынды, скалярлық көбейтінді, максимум, өнімділік','Қосымша модуль: СӨЖ материалындағы массив қосындысы мен 1/2/4/8 процесс бойынша өнімділікті зерттеу; қосымша авторлық есептер. Speedup S(p)=T(1)/T(p), efficiency E=S/p. Амдал: 1/((1−f)+f/p). Густафсон: p−α(p−1).','Деректер → жұмыс бөліктері → локал есеп → MPI_Reduce → салыстыру']];
// Each row: question, correct answer, three distractors (or numerical answer).
const BANK=[
`MPI толық атауы?|Message Passing Interface|Memory Process Instruction|Multi Program Index|Matrix Processing Input
Ранг нені білдіреді?|Коммуникатордағы процесс нөмірін|CPU жиілігін|Массив ұзындығын|Хабар көлемін
MPI_COMM_WORLD не қамтиды?|Іске қосылған бастапқы процестерді|Тек P0|Тек тақ рангтерді|Тек ағындарды
MPI_Init қызметі?|MPI ортасын бастау|Массивті бөлу|Хабарды сұрыптау|Ортаны аяқтау
MPI_Finalize қызметі?|MPI жұмысын аяқтау|Жаңа ранг құру|Дерек тарату|Рангты анықтау
MPI_Initialized не тексереді?|MPI_Init орындалғанын|MPI_Finalize орындалғанын|CPU санын|Дерек түрін
MPI_Comm_size нені береді?|Процестер санын|Ағымдағы рангті|Буфер байтын|Tag мәнін
MPI_Comm_rank нені береді?|Ағымдағы рангті|Процестер санын|Желі жылдамдығын|Қате жолын
4 процестегі соңғы ранг?|3|4|1|5
mpiexec -n 6 program.exe не істейді?|6 MPI процесін іске қосады|6 файл жасайды|6 ағын міндетті жасайды|6 рет компиляциялайды
SPMD толық мағынасы?|Single Program, Multiple Data|Single Process, Multiple Devices|Shared Program, Many Directions|Serial Program, Mixed Data
SISD дегеніміз?|Single Instruction, Single Data|Single Instruction, Multiple Data|Multiple Instruction, Single Data|Multiple Instruction, Multiple Data
SIMD дегеніміз?|Single Instruction, Multiple Data|Single Instruction, Single Data|Multiple Instruction, Single Data|Multiple Instruction, Multiple Data
MIMD дегеніміз?|Multiple Instruction, Multiple Data|Single Instruction, Multiple Data|Single Instruction, Single Data|Multiple Instruction, Single Data
MISD дегеніміз?|Multiple Instruction, Single Data|Single Instruction, Multiple Data|Multiple Instruction, Multiple Data|Single Instruction, Single Data
Таратылған жадының ерекшелігі?|Процестердің жеке адрес кеңістігі|Бір ғана ортақ айнымалы|Барлық массив автоматты ортақ|Ранг болмайды
PT4 Solve ішінде MPI_Init қайта шақыру керек пе?|Жоқ|Иә|Тек тақ рангте|Тек P0-де
MPIBegin3: P2-де 7 берілсе нәтиже?|14|7|3.5|21
MPIBegin5: P1-де [2,4,6] нәтижесі?|4|12|6|2
MPIBegin5: P0-де [2,4,6] нәтижесі?|12|4|6|2`,
`MPI_Send міндеті?|Хабар жіберу|Хабар қабылдау|Коммуникатор құру|Редукция жасау
MPI_Recv міндеті?|Хабар қабылдау|Хабар жіберу|Топ құру|Ранг өзгерту
Tag қызметі?|Хабарларды ажырату|CPU санын көбейту|Рангті жою|Жадты босату
MPI_ANY_SOURCE қандай параметр?|Кез келген жіберушіден қабылдау|Кез келген тип|Кез келген коммуникатор|Кез келген өлшем
MPI_ANY_TAG мағынасы?|Кез келген tag|Кез келген ранг|Кез келген буфер|Кез келген процесс саны
MPI_Status не береді?|Хабар метадеректерін|Жүйе паролін|CPU температурасын|Кодтың жол санын
MPI_Get_count не анықтайды?|Қабылданған элемент санын|Жіберушінің RAM көлемін|Рангтің тобын|Компилятор нұсқасын
MPI_Probe не істейді?|Хабарды қабылдамай сипаттамасын қарайды|Хабарды өшіреді|Барлық процесті тоқтатады|Топ жасайды
MPI_Sendrecv пайдасы?|Жіберу мен қабылдауды бір шақыруда орындау|Тек локал қосынды|Компиляция жасау|Рангты қайта атау
MPI_Isend қай типтегі операция?|Non-blocking|Тек collective|Blocking receive|Топология
MPI_Irecv нәтижесі қандай объект?|MPI_Request|MPI_Group|MPI_Op|MPI_File
MPI_Wait қызметі?|Сұраныстың аяқталуын күту|Компиляторды ашу|Рангты жою|Буферді тарату
MPI_Test қызметі?|Аяқталуды блоктамай тексеру|Міндетті ұзақ күту|Қосынды табу|Тип құру
Deadlock деген не?|Өзара күту салдарынан тоқтау|Үдеудің артуы|Рангтың нөл болуы|Кодтың сәтті бітуі
Send аяқталса буферді қайта қолдануға бола ма?|Иә|Жоқ|Тек P0|Тек MPI_Bcast
K=4 оңға сақина: P0 кімнен алады?|P3|P1|P2|P0
MPIBegin24: P2 серіктесі?|P3|P1|P0|P2
MPIBegin7-де кім қабылдайды?|P0|Барлығы|Тек P1|Тек соңғы ранг
MPIBegin26-да рет қалай анықталады?|Tag бойынша|Дерек шамасы бойынша|Жад адресі бойынша|Кездейсоқ
Recv буфері тым кіші болса ықтимал қате?|MPI_ERR_TRUNCATE|MPI_ERR_COMM|MPI_ERR_RANK|MPI_ERR_TAG`,
`MPI_Reduce нәтиже қайда?|Root процесінде|Барлық процесте|Тек соңғы рангте|Ешқайда
MPI_Allreduce нәтиже қайда?|Барлық қатысушыда|Тек root-та|Тек P1|Тек сыртқы файлда
MPI_SUM амалы?|Қосу|Көбейту|Минимум|Максимум
MPI_PROD амалы?|Көбейту|Қосу|Минимум|Ранг табу
MPI_MIN амалы?|Минимум|Максимум|Қосынды|Көбейтінді
MPI_MAX амалы?|Максимум|Минимум|Орташа|Бөлу
MPI_MINLOC қай жұпты береді?|Минимум және индекс|Қосынды және орташа|Тек максимум|Тек ранг
MPI_MAXLOC тең мәнде қай индекс?|Кіші индекс|Үлкен индекс|Кездейсоқ индекс|Тек соңғы
MPI_Scan қандай есеп?|Префикстік редукция|Жай хабар жіберу|Толық сұрыптау|Типті босату
MPI_Exscan ерекшелігі?|Ағымдағы рангті қоспай есептеу|Барлығын қосу|Тек root|Блоксыз қабылдау
MPI_Reduce_scatter не істейді?|Редукциялап бөліктерге таратады|Тек хабар күтеді|Граф құрады|Тек файлға жазады
MPI_Type_contiguous не сипаттайды?|Қатар орналасқан бірдей элементтерді|Тек символды|Процестер тобын|Хабар тегін
MPI_Type_vector не сипаттайды?|Тұрақты қадамды блоктарды|Топтық рангтерді|CPU жиілігін|Кездейсоқ сандарды
MPI_Type_indexed не қолданады?|Блок ұзындықтары мен ығысуларды|Тек бір рангті|Тек MPI_SUM|Тек stdout
MPI_Type_create_struct не үшін?|Аралас тип өрістерін сипаттау|Процестерді өлтіру|Хабар сұрыптау|Root өзгерту
MPI_Type_commit қызметі?|Типті қолдануға дайындау|Типті босату|Дерек жіберу|MPI аяқтау
MPI_Type_free қызметі?|Тип ресурсын босату|Типті құру|Қабылдау|Блоктау
MPI_Pack нәтижесі?|Қапталған буфер|Жаңа топология|Жаңа ранг|Жаңа процесс
MPI_Unpack қызметі?|Буферден бастапқы типтерді шығару|Қаптау|Коммуникатор құру|Үдеуді есептеу
[2,3,4] үшін MPI_PROD?|24|9|4|2`,
`MPI_Bcast нәтижесі?|Root дерегін бәріне тарату|Барлық мәнді бір жерде жинау|Тип құру|Процесті өшіру
MPI_Scatter қызметі?|Root массивін бөліп тарату|Толық массивті қайталау|Тек ранг алу|Топ құру
MPI_Gather қызметі?|Бөліктерді root-та жинау|Бөліктерді тарату|Тек бір мән жіберу|Топология құру
MPI_Allgather айырмашылығы?|Жиналған дерек барлық процесте|Тек root-та|Тек P0 жібермейді|Тек топтық ранг
MPI_Alltoall не жасайды?|Әр процесс әрқайсысына бөлік жібереді|Тек root таратады|Тек жұптар алмасады|Тек P0 қабылдайды
Scatterv қандай жағдайда?|Бөлік ұзындықтары әртүрлі|Барлық бөлік бірдей болуы міндетті|Тек бір процесс|MPI_Init алдында
Displacements нені көрсетеді?|Буфердегі блок ығысуын|Ранг жиілігін|Желі адресін|MPI нұсқасын
MPI_Barrier қызметі?|Қатысушыларды синхрондау|Дерек қосу|Жаңа массив|Файл құру
MPI_Group не сипаттайды?|Процестердің реттелген жиынын|Желі пакетін|C++ типін|Хабар санын
MPI_Comm_split не қолданады?|Color және key|Tag және count|Source және буфер|T және f
MPI_UNDEFINED color берілсе?|MPI_COMM_NULL|MPI_COMM_WORLD|MPI_COMM_SELF|MPI_SUM
MPI_Comm_dup не жасайды?|Жеке контексті коммуникатор көшірмесі|Жаңа физикалық CPU|Жаңа MPI типі|Қосымша ранг
MPI_Comm_free қызметі?|Коммуникатор ресурсын босату|Барлық MPI тоқтату|Рангті сұрыптау|Хабар жіберу
Коллективке кім қатысады?|Коммуникатордың барлық мүшесі|Тек root|Тек P1|Тек жіберушілер
4 процесс, 3 саннан Scatter: root-та неше сан?|12|7|4|3
P0:[1,2], P1:[3,4] Alltoall P1 нәтижесі?|2,4|1,3|1,2|3,4
MPIBegin38-де P2 қанша сан алады?|4|2|3|5
MPIBegin71: K=5, жұп топ құрамы?|0,2,4|1,3|0,1,2|2,3,4
MPI_Comm_create қандай тип қабылдайды?|MPI_Group|MPI_Status|MPI_Request|MPI_Op
Әртүрлі өлшемді нәтижелерді бәріне жинау?|MPI_Allgatherv|MPI_Scatter|MPI_Send|MPI_Barrier`,
`Виртуалды топология нені сипаттайды?|Логикалық көршілікті|CPU физикалық температурасын|Жад көлемін|Python нұсқасын
MPI_Dims_create қызметі?|Тор өлшемдерін таңдау|Хабар жіберу|Тип құру|Топты босату
MPI_Cart_create не құрады?|Декарт коммуникаторын|Графтың пакетін|Жаңа файлды|Жаңа CPU
MPI_Cart_coords не береді?|Ранг координаттарын|Барлық массивті|Хабар тегін|Файл атауын
MPI_Cart_rank не береді?|Координат бойынша ранг|Ранг бойынша координат|Дерек типі|Жүйе жадын
MPI_Cart_shift не анықтайды?|Жіберуші және қабылдаушы көршіні|Жалпы қосындыны|Компиляция уақытын|Буфер түрін
MPI_Cart_sub қызметі?|Торды ішкі коммуникаторларға бөлу|Барлық процесті өшіру|Тек бір хабар|Рангты жою
MPI_Graph_create не үшін?|Графтық топология жасау|Матрицаны көбейту|Деректі қаптау|Жиілік өлшеу
MPI_Graph_neighbors не береді?|Көршілердің рангтерін|Процессор маркасын|Жад көлемін|Барлық мәннің қосындысын
Периодты өлшем дегеніміз?|Шеттен келесі шетке жалғану|Шетте процесс өшуі|Ранг қайта басталмауы|Тек сызықтық байланыс
Периодсыз шеткі көрші жоқ болса?|MPI_PROC_NULL|MPI_ANY_SOURCE|MPI_COMM_WORLD|MPI_INT
2×3 торда reorder=false, P4 координаты?|1,1|0,4|2,1|1,2
2×3 торда (1,2) ранг?|5|4|3|6
N=4 сақинада P3 келесі көршісі?|P0|P2|P1|P3
Жұлдыз орталығының дәрежесі K түйінде?|K−1|K|1|0
MPIBegin86: P4 қай бағаннан алады?|P0|P1|P2|P3
MPIBegin91 үшін жарамды K?|8|6|5|10
MPIBegin94-де қай өлшем периодты?|Екінші|Бірінші|Екеуі де|Ешқайсысы
MPIBegin96: K=6, P3 қайдан алады?|P5|P2|P4|P0
MPIBegin98: K=5, P0 көршілері?|1,3|2,4|1,2|3,4`,
`Speedup формуласы?|T(1)/T(p)|T(p)/T(1)|T(p)×p|T(1)+T(p)
Efficiency үлесі формуласы?|S(p)/p|S(p)×p|p/S(p)|T(1)×p
T1=12, T4=3: Speedup?|4|3|12|0.25
S=3, p=4: тиімділік %?|75|25|100|12
Амдал заңы нені шектейді?|Тұрақты есеп көлеміндегі үдеуді|Массив индексін|MPI тегін|Процесс рангін
f=0.8, p=4: Амдал үдеуі?|2.5|4|0.8|5
Густафсон формуласы?|p−α(p−1)|p+α(p−1)|1/p|α/p
Strong scaling шарты?|Есептің жалпы көлемі тұрақты|Әр процесс жұмысы тұрақты|Процестер саны тұрақты|Тек бір CPU
Weak scaling шарты?|Әр процесс жұмысы тұрақты|Жалпы көлем тұрақты|Жұмыс нөл|Тек бір ранг
Latency нені білдіреді?|Хабардың бастапқы кідірісін|Жад көлемін|Процесс санын|Қосындыны
Bandwidth нені білдіреді?|Уақыт бірлігіндегі дерек көлемін|Рангті|Массивтің бірінші мәнін|Қате кодын
Load balancing мақсаты?|Жұмысты біркелкі бөлу|Барлығын P0-ге беру|MPI-ді өшіру|Тек P1 есептеу
Dot product [1,2]·[3,4] нәтижесі?|11|10|7|24
N=10,p=3 тең бөлу өлшемдері?|4,3,3|3,3,3|5,5,0|2,2,6
MPI мен OpenMP айырмашылығы?|Хабар алмасу және ортақ жады ағындары|Екеуі де тек GPU|Екеуі де тек файл|MPI тек бір ағын
CUDA негізінен не үшін?|GPU параллель есептеулері|Тек SQL|MPI ранг құру|Файл атау
Өлшеу нәтижесін салыстыруда не дұрыс?|Бірдей есеп пен бірнеше қайталау|Жалған уақыт қою|Тек ең әдемі график|Тек бір өлшем
Communication overhead неден туады?|Хабар алмасу мен синхрондаудан|Тек арифметикадан|Тек монитордан|Тек түс таңдаудан
Монте-Карло қандай негізде?|Кездейсоқ сынақтар|Тек сұрыптау|Тек топология|Тек компиляция
S=2,p=8: тиімділік %?|25|50|75|100`];
const QUESTIONS=BANK.flatMap((b,m)=>b.trim().split('\n').map((line,i)=>{let [q,a,...wrong]=line.split('|');return {id:`${m+1}-${i+1}`,module:m+1,q,a,wrong,explanation:`Дұрыс жауап: ${a}. ${MODULES[m][2]}`};}));
const DIAGNOSTICS=[
['mpich.dll','PT for MPI (ескі MPICH) және runtime сәйкессіздігі.','PT for MPI-2 және сәйкес MS-MPI режимін таңдаңыз. where mpiexec; where mpich.dll. Кездейсоқ DLL жүктемеңіз.'],['msmpi.dll','Microsoft MPI runtime жоқ немесе PATH дұрыс емес.','MS-MPI runtime орнатыңыз. where mpiexec; where msmpi.dll; терминалды қайта ашыңыз.'],['sal.h','MinGW MS-MPI SDK SAL аннотацияларын танымайды.','SDK дұрыс орнатылғанын тексеріңіз; #define MSMPI_NO_SAL mpi.h алдында немесе -DMSMPI_NO_SAL.'],['mpi.h','MPI SDK include жолы жоқ.','echo %MSMPI_INC%; Code::Blocks → Search directories → Compiler: SDK Include.'],['pt4.h','PT4 жобасының include жолы жоқ.','PT4Panel Load → C:\\PT4Work → Code::Blocks C++; PT4 жасаған жобаны ашыңыз.'],['undefined reference','Линкер MPI кітапханасын қоспаған немесе архитектура сәйкес емес.','Linker settings → msmpi.lib; x64/x86 сәйкестігін тексеріңіз. g++ -dumpmachine.'],['g++ not found','Компилятор PATH-та жоқ.','where g++; Code::Blocks MinGW\\bin жолын қосыңыз.'],['mpiexec not recognized','MPI runtime PATH-та жоқ.','where mpiexec; MS-MPI runtime орнату; CMD қайта ашу.'],['architecture mismatch','32/64 биттік SDK және компилятор үйлеспейді.','g++ -dumpmachine; x86_64 үшін Lib\\x64; i686 үшін Lib\\x86.'],['Debug Win32','Win32 конфигурациясы 32 биттік.','x86 кітапханаларымен сәйкестендіріңіз немесе x64 конфигурациясын таңдаңыз.'],['AMD64','64 биттік x86 архитектура атауы (Intel-де де қолданылады).','g++ -dumpmachine; x86_64 және x64 SDK қолданыңыз.'],['Compilation failed','Компиляция немесе линкер қатесі.','Алғашқы error жолын оқыңыз; include, тип, ; және linker параметрлерін тексеріңіз.'],['Process timeout','Орындау шегінен асты немесе өзара күту.','Stop басыңыз; барлық Send/Recv tag, rank және ұжымдық шақыру ретін тексеріңіз.'],['Deadlock','Процестер бір-бірін күтеді.','MPI_Sendrecv немесе қауіпсіз рет; Irecv/Isend кейін Waitall.'],['MPI_ERR_RANK','Коммуникаторда ранг жарамсыз.','0≤rank<size; MPI_Comm_rank/size жаңа коммуникаторда тексеріңіз.'],['MPI_ERR_COUNT','Элемент саны теріс немесе жарамсыз.','count≥0; буфер ұзындығын тексеріңіз.'],['MPI_ERR_TRUNCATE','Қабылдау буфері хабардан кіші.','MPI_Probe + MPI_Get_count арқылы қажетті буферді бөліңіз.'],['MPI_ERR_COMM','Жарамсыз коммуникатор (COMM_NULL болуы мүмкін).','MPI_Comm_split нәтижесін тексеріңіз; free кейін қолданбаңыз.'],['ModuleNotFoundError','mpi4py осы Python интерпретаторында орнатылмаған.','python -m pip install mpi4py; python -c "from mpi4py import MPI; print(MPI.Get_library_version())".']];
const THEORY=[['Process','Жеке адрес кеңістігінде орындалатын бағдарлама данасы.'],['Thread','Бір процестің ортақ жадымен жұмыс істейтін орындау ағыны.'],['Shared memory','Бір жады кеңістігіндегі ағындар; синхрондау қажет.'],['Distributed memory','Жеке жадысы бар процестер деректі хабармен алмасады.'],['Race condition','Нәтиже бірлескен дерекке қол жеткізу ретіне тәуелді.'],['Synchronization','Орындау қадамдарының өзара келісімі.'],['Cluster / HPC','Бірлесіп үлкен есеп шығаратын компьютерлер жүйесі; High Performance Computing.'],['CPU / GPU','CPU әмбебап басқару мен аз ағынға, GPU көп біртекті операцияға бейім.'],['MPI / OpenMP / CUDA','MPI — процестер арасындағы хабар; OpenMP — ортақ жады ағындары; CUDA — NVIDIA GPU есептеуі.'],['SISD / SIMD / MISD / MIMD','Single Instruction Single Data; Single Instruction Multiple Data; Multiple Instruction Single Data; Multiple Instruction Multiple Data.'],['SPMD','Single Program, Multiple Data: бір бағдарламаның әр рангте бөлек дерекпен орындалуы.'],['Latency / Bandwidth','Кідіріс және өткізу қабілеті. T≈latency+bytes/bandwidth.'],['Scalability','Ресурс көбейгенде есептеу мүмкіндігінің артуы.'],['Load balancing','Жұмысты теңгеру: N/p және қалдықты алғашқы N%p рангке бөлу.'],['Deadlock','Процестердің бір-бірінің әрекетін шексіз күтуі.']];
// Reference with callable signatures; object-level mpi4py methods differ from C buffer methods.
const REF=[
['Init','int MPI_Init(int *argc, char ***argv)','MPI.Init()','Ортаны бастайды; mpi4py импорттағанда автоматты.'],['Finalize','int MPI_Finalize(void)','MPI.Finalize()','MPI жұмысын аяқтайды; PT4 өзі орындайды.'],['Initialized','int MPI_Initialized(int *flag)','MPI.Is_initialized()','Инициализация күйін flag арқылы береді.'],['Comm_rank','int MPI_Comm_rank(MPI_Comm comm, int *rank)','comm.Get_rank()','Ранг нөмірін rank параметріне жазады.'],['Comm_size','int MPI_Comm_size(MPI_Comm comm, int *size)','comm.Get_size()','Коммуникатордағы процесс саны.'],['Send','int MPI_Send(const void *buf, int count, MPI_Datatype type, int dest, int tag, MPI_Comm comm)','comm.Send(buf,dest,tag)','Блоктайтын жіберу. count — элемент саны.'],['Recv','int MPI_Recv(void *buf,int count,MPI_Datatype type,int source,int tag,MPI_Comm comm,MPI_Status *status)','comm.Recv(buf,source,tag,status)','Блоктайтын қабылдау. Буфер жеткілікті болуы керек.'],['Sendrecv','MPI_Sendrecv(sbuf,sc,st,dest,stag,rbuf,rc,rt,src,rtag,comm,status)','comm.Sendrecv(sbuf,dest,stag,rbuf,src,rtag)','Жіберу мен қабылдауды бірге орындайды.'],['Isend','MPI_Isend(buf,count,type,dest,tag,comm,&request)','comm.Isend(buf,dest,tag)','Сұраныс береді; Wait дейін буферді өзгертпеу.'],['Irecv','MPI_Irecv(buf,count,type,src,tag,comm,&request)','comm.Irecv(buf,src,tag)','Сұраныс береді; Wait дейін деректі пайдаланбау.'],['Wait','MPI_Wait(&request,&status)','request.Wait()','Сұраныстың аяқталуын күтеді.'],['Test','MPI_Test(&request,&flag,&status)','request.Test()','Аяқталуды тексереді.'],['Probe','MPI_Probe(source,tag,comm,&status)','comm.Probe(source,tag,status)','Күтілетін хабар метадеректері.'],['Get_count','MPI_Get_count(&status,type,&count)','status.Get_count(type)','Элемент санын анықтайды.'],['Reduce','MPI_Reduce(sbuf,rbuf,count,type,op,root,comm)','comm.Reduce(sbuf,rbuf,op,root)','Редукция нәтижесі root-та.'],['Allreduce','MPI_Allreduce(sbuf,rbuf,count,type,op,comm)','comm.Allreduce(sbuf,rbuf,op)','Редукция нәтижесі барлық процесте.'],['Reduce_scatter','MPI_Reduce_scatter(sbuf,rbuf,counts,type,op,comm)','comm.Reduce_scatter(sbuf,rbuf,counts,op)','Редукциядан кейін бөледі.'],['Scan','MPI_Scan(sbuf,rbuf,count,type,op,comm)','comm.Scan(sbuf,rbuf,op)','Префикстік редукция.'],['Exscan','MPI_Exscan(sbuf,rbuf,count,type,op,comm)','comm.Exscan(sbuf,rbuf,op)','Ағымдағы рангті қоспайтын префикс; P0 нәтижесі анықталмаған.'],['Type_contiguous','MPI_Type_contiguous(count,oldtype,&newtype)','oldtype.Create_contiguous(count)','Тұтас блок типі.'],['Type_vector','MPI_Type_vector(count,blocklength,stride,oldtype,&newtype)','oldtype.Create_vector(count,blocklength,stride)','Қадамды блоктар.'],['Type_indexed','MPI_Type_indexed(count,blocks,disp,oldtype,&newtype)','oldtype.Create_indexed(blocks,disp)','Әртүрлі блоктар.'],['Type_create_struct','MPI_Type_create_struct(count,blocks,byte_disp,types,&newtype)','MPI.Datatype.Create_struct(blocks,byte_disp,types)','Аралас тип, ығысу байтпен.'],['Type_commit','MPI_Type_commit(&type)','type.Commit()','Типті іске дайындау.'],['Type_free','MPI_Type_free(&type)','type.Free()','Типті босату.'],['Pack','MPI_Pack(buf,count,type,outbuf,outsize,&position,comm)','type.Pack(buf,outbuf,position,comm)','Типтелген деректі буферге қаптау.'],['Unpack','MPI_Unpack(buf,insize,&position,outbuf,count,type,comm)','type.Unpack(buf,position,outbuf,comm)','Буферден типтелген дерек шығару.'],['Bcast','MPI_Bcast(buf,count,type,root,comm)','comm.Bcast(buf,root)','Root буферін барлық процеске тарату.'],['Scatter','MPI_Scatter(sbuf,sc,st,rbuf,rc,rt,root,comm)','comm.Scatter(sbuf,rbuf,root)','Тең бөліктерге бөлу.'],['Scatterv','MPI_Scatterv(sbuf,counts,displs,st,rbuf,rc,rt,root,comm)','comm.Scatterv(sbuf,rbuf,root)','Әртүрлі көлемдегі бөліктерді тарату.'],['Gather','MPI_Gather(sbuf,sc,st,rbuf,rc,rt,root,comm)','comm.Gather(sbuf,rbuf,root)','Root-та жинау.'],['Gatherv','MPI_Gatherv(sbuf,sc,st,rbuf,counts,displs,rt,root,comm)','comm.Gatherv(sbuf,rbuf,root)','Айнымалы көлемді root-та жинау.'],['Allgather','MPI_Allgather(sbuf,sc,st,rbuf,rc,rt,comm)','comm.Allgather(sbuf,rbuf)','Барлығында жинау.'],['Allgatherv','MPI_Allgatherv(sbuf,sc,st,rbuf,counts,displs,rt,comm)','comm.Allgatherv(sbuf,rbuf)','Айнымалы көлемді барлығында жинау.'],['Alltoall','MPI_Alltoall(sbuf,sc,st,rbuf,rc,rt,comm)','comm.Alltoall(sbuf,rbuf)','Әрқайсысынан әрқайсысына.'],['Alltoallv','MPI_Alltoallv(sbuf,sc,sd,st,rbuf,rc,rd,rt,comm)','comm.Alltoallv(sbuf,rbuf)','Әртүрлі бөліктермен алмасу.'],['Barrier','MPI_Barrier(comm)','comm.Barrier()','Синхрондау.'],['Comm_group','MPI_Comm_group(comm,&group)','comm.Get_group()','Коммуникатор тобы.'],['Group_incl','MPI_Group_incl(group,n,ranks,&newgroup)','group.Incl(ranks)','Ішкі топ.'],['Comm_create','MPI_Comm_create(comm,group,&newcomm)','comm.Create(group)','Топтан коммуникатор құру.'],['Comm_split','MPI_Comm_split(comm,color,key,&newcomm)','comm.Split(color,key)','Топтарға бөлу.'],['Comm_dup','MPI_Comm_dup(comm,&newcomm)','comm.Dup()','Жаңа контекст.'],['Comm_free','MPI_Comm_free(&comm)','comm.Free()','Коммуникаторды босату.'],['Dims_create','MPI_Dims_create(nnodes,ndims,dims)','MPI.Compute_dims(nnodes,ndims)','Тор өлшемдерін есептеу.'],['Cart_create','MPI_Cart_create(comm,ndims,dims,periods,reorder,&cart)','comm.Create_cart(dims,periods,reorder)','Декарт топологиясы.'],['Cart_coords','MPI_Cart_coords(cart,rank,maxdims,coords)','cart.Get_coords(rank)','Координаттар.'],['Cart_rank','MPI_Cart_rank(cart,coords,&rank)','cart.Get_cart_rank(coords)','Координаттан ранг.'],['Cart_shift','MPI_Cart_shift(cart,direction,disp,&source,&dest)','cart.Shift(direction,disp)','Көршілер.'],['Cart_sub','MPI_Cart_sub(cart,remain_dims,&sub)','cart.Sub(remain_dims)','Ішкі тор.'],['Graph_create','MPI_Graph_create(comm,nnodes,index,edges,reorder,&graph)','comm.Create_graph(index,edges,reorder)','Граф топологиясы.'],['Graph_neighbors','MPI_Graph_neighbors(graph,rank,maxneighbors,neighbors)','graph.Get_neighbors(rank)','Көршілер.'],['Graph_neighbors_count','MPI_Graph_neighbors_count(graph,rank,&count)','graph.Get_neighbors_count(rank)','Көршілер саны.']];
