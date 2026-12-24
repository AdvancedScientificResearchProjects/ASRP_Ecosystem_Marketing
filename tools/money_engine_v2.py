#!/usr/bin/env python3
"""Evidence-linked ASRP ecosystem graph and dependency-free interactive WebGL money engine.

Outputs:
  docs/valuation/data/money_engine_v2.json
  docs/valuation/data/money_engine_sources.json
  docs/valuation/data/money_engine_financial_edges.json
  docs/valuation/data/money_engine_claims.json
  docs/assets/interactive/money-engine/index.html
  docs/assets/interactive/money-engine/app.js
  docs/assets/interactive/money-engine/styles.css
  docs/assets/infographics/money-engine-v2.en.svg/.ru.svg

This generator deliberately keeps facts, owner statements, models, targets and
concepts separate. It is a graph/data generator first; visual acceptance is
performed by tools/visual_audit.py and browser QA, not by this file alone.
"""
from __future__ import annotations
import json, os, html, math, random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'docs' / 'valuation' / 'data'
INTERACTIVE = ROOT / 'docs' / 'assets' / 'interactive' / 'money-engine'
INFO = ROOT / 'docs' / 'assets' / 'infographics'
for p in (DATA, INTERACTIVE, INFO): p.mkdir(parents=True, exist_ok=True)

SOURCES = [
 {"id":"S001","type":"repository","title":"Arcanum12th course.yaml","path":"../ASRP_Arcanum12th_Extrasensory_Course/course.yaml","url":"https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Extrasensory_Course/blob/main/course.yaml","status":"VERIFIED_REPOSITORY_EVIDENCE","note":"Exact course title and status=draft."},
 {"id":"S002","type":"repository","title":"Course release readiness","path":"../ASRP_Arcanum12th_Extrasensory_Course/reports/session67_course/RELEASE_READINESS.md","url":"https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Extrasensory_Course/blob/main/reports/session67_course/RELEASE_READINESS.md","status":"VERIFIED_REPOSITORY_EVIDENCE","note":"Scientific review, human safety review and publication are pending/not authorized."},
 {"id":"S003","type":"legal_registry","title":"Entity and contract audit","path":"../ASRP_Legal_Entities_and_Contracts_Registry/ENTITY_AND_CONTRACT_AUDIT.md","url":"https://github.com/AdvancedScientificResearchProjects/ASRP_Legal_Entities_and_Contracts_Registry/blob/main/ENTITY_AND_CONTRACT_AUDIT.md","status":"VERIFIED_REPOSITORY_EVIDENCE","note":"Repository audit states no executed supplier/customer contracts are held."},
 {"id":"S004","type":"legal_draft","title":"Neiry outreach draft","path":"../ASRP_Legal_Entities_and_Contracts_Registry/drafts/NEIRY_OUTREACH_DRAFT.ru.md","url":"https://github.com/AdvancedScientificResearchProjects/ASRP_Legal_Entities_and_Contracts_Registry/blob/main/drafts/NEIRY_OUTREACH_DRAFT.ru.md","status":"VERIFIED_REPOSITORY_EVIDENCE","note":"Draft only; CL-002 and CL-003 block sending; no Neiry authorization is evidenced."},
 {"id":"S005","type":"due_diligence","title":"Financial ledger","path":"../ASRP_Investment_Due_Diligence_and_Deal_Analysis/registry/FINANCIAL_LEDGER.csv","url":"https://github.com/AdvancedScientificResearchProjects/ASRP_Investment_Due_Diligence_and_Deal_Analysis/blob/main/registry/FINANCIAL_LEDGER.csv","status":"VERIFIED_REPOSITORY_EVIDENCE","note":"DARPA requests are recorded as rejected; requested is not received."},
 {"id":"S006","type":"publication","title":"Banchenko Market DOI metadata","path":None,"url":"https://doi.org/10.55186/2413046X_2023_8_8_414","status":"PUBLIC_SOURCE","note":"Crossref metadata retrieved; article discusses NFT/consciousness-market concepts."},
 {"id":"S007","type":"publication","title":"Lucid dreaming / Banchenko Algorithm","path":None,"url":"https://www.researchgate.net/publication/370913525_Research_on_methods_of_inducing_lucid_dreaming_in_the_framework_of_Ban-chenko_Algorithm","status":"PUBLIC_SOURCE_UNRETRIEVED","note":"ResearchGate returned HTTP 403 during automated retrieval; do not promote claims beyond local citations."},
 {"id":"S008","type":"repository","title":"ASRP.media drafts","path":"../ASRP_ASRP.media_Newsroom_Drafts","url":"https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.media_Newsroom_Drafts","status":"VERIFIED_REPOSITORY_EVIDENCE","note":"Draft newsroom artifacts, fact-check and legal workflow files exist."},
 {"id":"S009","type":"repository","title":"ASRP.art technical/publication corpus","path":"../ASRP_Axionetic_Sensing_Reactions_Platform_in_Art","url":"https://github.com/AdvancedScientificResearchProjects/ASRP_Axionetic_Sensing_Reactions_Platform_in_Art","status":"VERIFIED_REPOSITORY_EVIDENCE","note":"Research platform and bilingual publication materials exist; claims remain hypothesis-bounded."},
 {"id":"S010","type":"owner_statement","title":"Owner description in task brief","path":None,"url":None,"status":"OWNER_STATED_NOT_VERIFIED","note":"DAAT/chocolate sales, referral relationships and ecosystem pathways require independent evidence."},
 {"id":"S011","type":"project_docs","title":"Money engine specification","path":"../MONEY_ENGINE_TZ.md","url":None,"status":"VERIFIED_REPOSITORY_EVIDENCE","note":"Prior eight-contour specification; incomplete relative to the expanded owner brief."},
 {"id":"S012","type":"model","title":"Funding participation model","path":"money_engine.json / funding_programs.json","url":None,"status":"MODELLED_POTENTIAL","note":"Probability-weighted EV is a model, not awarded funding."},
 {"id":"S013","type":"unknown","title":"Affiliate/referral commission terms","path":None,"url":None,"status":"UNKNOWN","note":"Official commission rate and executed agreement not located; never infer a percentage."},
 {"id":"S014","type":"github","title":"Funding-stack raw SVG","path":None,"url":"https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/raw/main/docs/assets/diagrams/06-funding-stack.en.svg","status":"VERIFIED_PUBLIC_ASSET","note":"Used for visual QA; not financial evidence."},
]

# Labels are bilingual by design; no mixed-language prose is generated into a twin.
N = []
def node(id, group, en, ru, status, evidence=None, x=0, y=0, z=0, revenue=None, detail_en='', detail_ru=''):
    N.append({"id":id,"group":group,"label_en":en,"label_ru":ru,"status":status,"evidence":evidence or [],"x":x,"y":y,"z":z,"revenue_lines":revenue or [],"detail_en":detail_en,"detail_ru":detail_ru})

# Coordinates are a spatial graph, not a four-column card table.
node('hub','hub','ASRP ECOSYSTEM','ЭКОСИСТЕМА ASRP','VERIFIED_REPOSITORY_EVIDENCE',['S011'],0,0,0,[], 'Central coordination and evidence hub','Центральный координационный и доказательный хаб')
node('audience','audience','Audience / public','Аудитория / публика','MODELLED_POTENTIAL',['S008'], -8,-4,-5,[], 'Readers, viewers, participants and buyers','Читатели, зрители, участники и покупатели')
node('media','channel','ASRP.media / video','ASRP.media / видео','VERIFIED_REPOSITORY_EVIDENCE',['S008'], -6,-1,-4,['CPM/CPC; sponsorship; video contracts'], 'Newsroom drafts exist; audience monetisation remains modelled','Черновики редакции существуют; монетизация аудитории моделируется')
node('science','channel','ASRP.science / papers','ASRP.science / статьи','MODELLED_POTENTIAL',['S009'], -6,3,-4,['APC; subscriptions; institutional access'], 'Publication platform and APC economics require verification','Платформа и APC требуют верификации')
node('social','channel','Social distribution','Социальное распространение','MODELLED_POTENTIAL',['S008'], -4,-6,-2,['video ads; sponsorship'], 'News and video can distribute to new audiences','Новости и видео могут приводить новую аудиторию')
node('school','education','Arcanum12th School','Школа Arcanum12th','VERIFIED_REPOSITORY_EVIDENCE',['S001','S002'], -4,-1,-2,['course fees; certification'], 'Course repository is draft; publication not authorized','Репозиторий курса в draft; публикация не разрешена')
node('course_extra','education','Neuroengineering / extrasensory course','Нейроинженерия / экстрасенсорика','VERIFIED_REPOSITORY_EVIDENCE',['S001','S002'], -3,1,-1,['enrollment fee'], 'Exact repository title retained; scientific claims remain bounded','Сохранено точное название; научные утверждения ограничены')
node('course_dream','education','Lucid dreaming / Banchenko Algorithm','Осознанные сновидения / алгоритм Банченко','PUBLIC_SOURCE_UNRETRIEVED',['S007'], -3,-3,-1,['course fee; product attach'], 'Publication URL is known but automated retrieval was blocked','URL публикации известен, автоматическая загрузка заблокирована')
node('course_uap','education','UAP reverse engineering','Реверс-инжиниринг UAP','TARGET',['S011'], -2,5,-1,['course fee; certification'], 'Target programme; contract pathway not realized','Целевая программа; контрактный поток не реализован')
node('course_body','education','Human development / body preparation','Развитие человека / подготовка тела','MODELLED_POTENTIAL',['S001'], -1,-6,-1,['course fee'], 'Bodybuilding and cognition pathway requires course-level evidence','Связь бодибилдинга и когнитивного обучения требует доказательств')
node('offer','legal','Public offer / participant agreement','Публичная оферта / договор участника','UNKNOWN',['S003'], -1,-1,1,['legal prerequisite'], 'Must be located and checked before treating enrolment/data flows as operational','Нужно найти и проверить до признания потоков обучения/данных работающими')
node('consent','legal','Consent + data governance','Согласие + управление данными','REQUIRES_VERIFICATION',['S003','S004'], 1,-3,2,['legal prerequisite'], 'Neurodata cannot be commercialised by assumption','Нейроданные нельзя коммерциализировать по умолчанию')
node('neuro','data','Neurointerfaces / biosensors','Нейроинтерфейсы / биосенсоры','REQUIRES_VERIFICATION',['S004'], 1,0,2,['dealer commission UNKNOWN'], 'Neiry is a proposed contact, not an evidenced dealer relationship','Neiry — потенциальный контакт, а не подтверждённый дилерский договор')
node('dreamdata','data','Dream diaries + EEG/GSR/ANS','Дневники снов + ЭЭГ/КГР/ВНС','MODELLED_POTENTIAL',['S001','S007'], 2,-4,3,['data service only if lawful'], 'Research data pathway; no claim that commercial access exists','Исследовательский поток; коммерческий доступ не подтверждён')
node('research','research','Research programme','Исследовательская программа','VERIFIED_REPOSITORY_EVIDENCE',['S009','S011'], 2,2,3,['grant-funded; contract-funded'], 'Multiple repositories contain research directions','Несколько репозиториев содержат исследовательские направления')
node('publication','research','Scientific publication','Научная публикация','MODELLED_POTENTIAL',['S009','S011'], 4,2,4,['APC; trust; grant leverage'], 'Publication creates evidence and attention, not automatic revenue','Публикация создаёт доказательства и внимание, но не гарантирует доход')
node('news','media','Science news','Научная новость','MODELLED_POTENTIAL',['S008'], 4,-1,4,['CPM/CPC; sponsorship'], 'Requires editorial and legal review','Требует редакционной и юридической проверки')
node('cert','credential','Certification / examination','Сертификация / экзамен','MODELLED_POTENTIAL',['S001','S011'], 3,5,3,['exam fee'], 'Potential model; no executed certification price found','Потенциальная модель; цена сертификации не найдена')
node('censor','role','ASRP.art censor / verifier','Цензор / верификатор ASRP.art','CONCEPT',['S009','S011'], 5,5,4,['verification fee UNKNOWN'], 'Graduate pathway and role concept; no operating payroll/contract evidence','Концепция роли выпускника; договоров и выплат не найдено')
node('graduates','role','Graduate pathways','Траектории выпускников','MODELLED_POTENTIAL',['S001','S011'], 6,0,5,['teacher; researcher; censor; engineer'], 'Graduates may become teachers, researchers, censors or engineers; pathway must be formalised','Выпускники могут стать преподавателями, исследователями, цензорами или инженерами')
node('market','product','ASRP.market / ASRP.shop','ASRP.market / ASRP.shop','TARGET',['S011'], 6,-3,5,['store margin; direct sales'], 'Store and product pages require separate verification','Магазин и карточки товаров требуют отдельной проверки')
node('daat','product','DAAT Crystal','Кристалл DAAT','OWNER_STATED_NOT_VERIFIED',['S010'], 5,7,4,['10 × $3,500 = $35,000 stated'], 'OWNER-STATED / NOT VERIFIED: shipment and receipts not independently verified','Отгрузка и receipts независимо не проверены')
node('chocolate','product','19-channel chocolate','Шоколад 19-канальный','OWNER_STATED_NOT_VERIFIED',['S010','S007'], 4,-7,4,['60 × €50 ≈ $3,240 stated'], 'OWNER-STATED / NOT VERIFIED: research context requires source review','Продажи заявлены владельцем; исследовательский контекст требует проверки')
node('sleep','product','Sleep ecosystem products','Товары экосистемы сна','MODELLED_POTENTIAL',['S011','S013'], 3,-8,3,['affiliate/dealer rate UNKNOWN'], 'Product list is a potential market; rates/contracts unknown','Перечень потенциального рынка; ставки и договоры неизвестны')
node('neuroproduct','product','Neurointerface purchase','Покупка нейроинтерфейса','MODELLED_POTENTIAL',['S004','S013'], 5,-9,4,['dealer commission UNKNOWN'], 'Banner-to-purchase path is not contract-verified','Путь баннер → покупка не подтверждён договором')
node('inspira','product','Inspira / BFS instruments','Inspira / BFS-инструменты','VERIFIED_REPOSITORY_EVIDENCE',['S009','S011'], 7,-7,4,['product margin modelled'], 'Product/research direction exists; live sales status separate','Направление продукта/исследования существует; продажи проверяются отдельно')
node('gms','technology','GMS state layer','Слой состояний GMS','CONCEPT',['S006','S011'], 5,-5,5,['forecast product potential'], 'Architecture/concept; no live exchange revenue evidence','Архитектура/концепция; доход работающей биржи не подтверждён')
node('gfs','technology','GFS forecasting','Прогнозирование GFS','TARGET',['S005','S011'], 7,-4,5,['B2G/B2B/B2C forecast sales'], 'Target commercial path calibrated by DD history','Целевой коммерческий поток откалиброван историей DD')
node('kapusta','market','Kapusta / state rewards','Капуста / награды за состояния','CONCEPT',['S006','S011'], 8,-6,5,['emission; fees; rewards'], 'No issued token/live exchange treated as fact','Выпущенный токен/работающая биржа не считаются фактом')
node('nft','market','NFT / consciousness economy','NFT / экономика сознания','CONCEPT',['S006'], 8,-8,5,['NFT sales; transaction fees'], 'Conceptual models from publication','Концептуальные модели из публикации')
node('uaptech','technology','Earth technology from UAP research','Земные технологии из UAP-исследований','TARGET',['S011'], 8,4,5,['contracts; licensing'], 'Target, not realized revenue','Цель, а не реализованная выручка')
node('time','technology','Temporal engineering / Time Machine','Темпоральная инженерия / машина времени','CONCEPT',['S011'], 8,7,5,['grant/contract target'], 'ASRP_Time_Machine local folder is empty in baseline audit','Локальная папка ASRP_Time_Machine пуста в базовом аудите')
node('grant','funding','Grants / foundations','Гранты / фонды','MODELLED_POTENTIAL',['S005','S012'], 9,1,5,['$372K probability-weighted EV'], 'Requested and awarded amounts are separate','Запрошенные и присуждённые суммы разделены')
node('tender','funding','Tenders / defence contracts','Тендеры / оборонные контракты','TARGET',['S005','S011'], 10,4,5,['$5–25M/programme target'], 'DARPA ledger cases are rejected; target envelope is not income','Кейсы DARPA в ledger отклонены; целевой диапазон не является доходом')
node('course_rev','revenue','Course revenue','Выручка курсов','MODELLED_POTENTIAL',['S001','S002'], 8,0,6,['fee UNKNOWN'], 'Price and paid enrolment count require evidence','Цена и оплаченные зачисления требуют доказательств')
node('media_rev','revenue','Media/video/advertising revenue','Доход медиа/видео/рекламы','MODELLED_POTENTIAL',['S008'], 8,-2,6,['CPM/CPC; YouTube; sponsorship'], 'No realized amount asserted here','Фактическая сумма здесь не утверждается')
node('apc_rev','revenue','APC / subscription revenue','APC / подписки','MODELLED_POTENTIAL',['S009','S011'], 8,2,6,['APC UNKNOWN'], 'Journal economics require official price list','Экономика журнала требует официального прайс-листа')
node('dealer_rev','revenue','Dealer / affiliate commission','Дилерская / партнёрская комиссия','UNKNOWN',['S003','S004','S013'], 8,-10,6,['rate UNKNOWN'], 'No commission percentage found in verified materials','Процент комиссии не найден в проверенных материалах')
node('product_rev','revenue','Product/store sales','Продажи продуктов/магазина','MODELLED_POTENTIAL',['S010','S011'], 10,-3,6,['DAAT/chocolate/shop scenarios'], 'Stated and forecast amounts are separate','Заявленные и прогнозные суммы разделены')
node('contract_rev','revenue','Contract/licensing revenue','Контракты / лицензирование','TARGET',['S005','S011'], 11,4,6,['target $5–25M/programme'], 'No awarded contract treated as received','Ни один присуждённый контракт не считается полученным')
node('feedback','feedback','Reinvest → research → attention → demand','Реинвест → исследования → внимание → спрос','MODELLED_POTENTIAL',['S011'], 2,8,7,['reinvestment loop'], 'Closed-loop hypothesis/model, not a realized cash flow','Гипотеза/модель замкнутого цикла, не подтверждённый денежный поток')

E = []
def edge(id, a, b, kind, status, evidence=None, label_en='', label_ru='', weight='medium'):
    E.append({"id":id,"from":a,"to":b,"flow_type":kind,"status":status,"evidence":evidence or [],"label_en":label_en,"label_ru":label_ru,"weight":weight})

edge('e01','audience','media','attention','MODELLED_POTENTIAL',['S008'],'watch/read','смотрят/читают')
edge('e02','media','audience','attention','MODELLED_POTENTIAL',['S008'],'news reaches new audience','новость приводит аудиторию')
edge('e03','audience','school','enrollment','MODELLED_POTENTIAL',['S001','S002'],'interest → enrollment','интерес → зачисление')
edge('e04','school','course_extra','education','VERIFIED_REPOSITORY_EVIDENCE',['S001'],'course delivery','проведение курса')
edge('e05','school','course_dream','education','MODELLED_POTENTIAL',['S001','S007'],'dream-art course','курс искусства снов')
edge('e06','school','course_uap','education','TARGET',['S011'],'future UAP engineering programme','будущая программа UAP')
edge('e07','school','course_body','education','MODELLED_POTENTIAL',['S001'],'body/brain preparation','подготовка тела/мозга')
edge('e08','course_extra','offer','legal','UNKNOWN',['S003'],'public offer required','требуется публичная оферта')
edge('e09','course_dream','offer','legal','UNKNOWN',['S003'],'public offer required','требуется публичная оферта')
edge('e10','offer','consent','legal','REQUIRES_VERIFICATION',['S003','S004'],'participant consent/data terms','согласие участника/данные')
edge('e11','course_extra','neuro','product','MODELLED_POTENTIAL',['S004','S013'],'banner/referral purchase','покупка по баннеру/рефералке')
edge('e12','course_dream','sleep','product','MODELLED_POTENTIAL',['S011','S013'],'sleep product attach','товары сна')
edge('e13','course_extra','dreamdata','data','MODELLED_POTENTIAL',['S001','S002'],'course measurements with consent','измерения курса с согласием')
edge('e14','course_dream','dreamdata','data','MODELLED_POTENTIAL',['S007'],'dream diary/biosignal input','дневник снов/биосигналы')
edge('e15','neuro','consent','legal','REQUIRES_VERIFICATION',['S004'],'device data governance','управление данными устройства')
edge('e16','dreamdata','research','data','MODELLED_POTENTIAL',['S001','S007'],'research dataset','исследовательский массив')
edge('e17','neuro','dealer_rev','money','UNKNOWN',['S003','S004','S013'],'dealer commission rate unknown','ставка дилерской комиссии неизвестна')
edge('e18','research','publication','research','MODELLED_POTENTIAL',['S009','S011'],'study → paper','исследование → статья')
edge('e19','publication','science','distribution','MODELLED_POTENTIAL',['S009'],'paper → ASRP.science','статья → ASRP.science')
edge('e20','publication','news','distribution','MODELLED_POTENTIAL',['S008','S011'],'paper → media story','статья → новость')
edge('e21','news','social','distribution','MODELLED_POTENTIAL',['S008'],'news → social channels','новость → соцсети')
edge('e22','social','audience','attention','MODELLED_POTENTIAL',['S008'],'distribution → new audience','распространение → новая аудитория')
edge('e23','course_extra','research','research','MODELLED_POTENTIAL',['S001','S002'],'course results → research','результаты курса → исследование')
edge('e24','course_dream','chocolate','product','OWNER_STATED_NOT_VERIFIED',['S007','S010'],'course product context','продукт в контексте курса')
edge('e25','course_extra','cert','credential','MODELLED_POTENTIAL',['S001','S011'],'training → exam','обучение → экзамен')
edge('e26','course_uap','cert','credential','TARGET',['S011'],'UAP training → certification','обучение UAP → сертификация')
edge('e27','cert','censor','role','CONCEPT',['S009','S011'],'certified graduate → censor','сертифицированный выпускник → цензор')
edge('e28','censor','daat','product','CONCEPT',['S011'],'verification of artefact','проверка артефакта')
edge('e29','daat','market','product','OWNER_STATED_NOT_VERIFIED',['S010'],'crystal → market sale','кристалл → продажа')
edge('e30','chocolate','market','product','OWNER_STATED_NOT_VERIFIED',['S010'],'chocolate → ASRP.market','шоколад → ASRP.market')
edge('e31','sleep','market','product','MODELLED_POTENTIAL',['S011','S013'],'partner product → shop','товар партнёра → магазин')
edge('e32','neuroproduct','market','product','MODELLED_POTENTIAL',['S004','S013'],'neurointerface → market link','нейроинтерфейс → ссылка магазина')
edge('e33','market','product_rev','money','MODELLED_POTENTIAL',['S010','S011'],'sale → store revenue','продажа → доход магазина')
edge('e34','media','media_rev','money','MODELLED_POTENTIAL',['S008'],'content → CPM/CPC/video','контент → CPM/CPC/видео')
edge('e35','science','apc_rev','money','MODELLED_POTENTIAL',['S009','S011'],'publication → APC/subscription','публикация → APC/подписка')
edge('e36','school','course_rev','money','MODELLED_POTENTIAL',['S001','S002'],'enrollment → course fee','зачисление → оплата курса')
edge('e37','research','grant','money','MODELLED_POTENTIAL',['S005','S012'],'research → grant application','исследование → грантовая заявка')
edge('e38','grant','research','money','MODELLED_POTENTIAL',['S005','S012'],'award/reimbursement if awarded','финансирование при присуждении')
edge('e39','course_uap','uaptech','research','TARGET',['S011'],'UAP course → earth technology','курс UAP → земные технологии')
edge('e40','uaptech','tender','money','TARGET',['S005','S011'],'technology → tender/contract','технология → тендер/контракт')
edge('e41','research','gms','data','CONCEPT',['S006','S011'],'research → GMS','исследование → GMS')
edge('e42','gms','gfs','data','TARGET',['S011'],'GMS → GFS','GMS → GFS')
edge('e43','gfs','kapusta','market','CONCEPT',['S006','S011'],'forecast accuracy → reward','точность прогноза → награда')
edge('e44','gfs','contract_rev','money','TARGET',['S005','S011'],'forecast → B2G/B2B contract','прогноз → B2G/B2B контракт')
edge('e45','kapusta','nft','market','CONCEPT',['S006'],'state economy → NFT models','экономика состояний → NFT-модели')
edge('e46','nft','market','money','CONCEPT',['S006'],'NFT/fees → market','NFT/комиссии → рынок')
edge('e47','course_uap','time','research','CONCEPT',['S011'],'UAP → temporal engineering','UAP → темпоральная инженерия')
edge('e48','time','grant','money','TARGET',['S011'],'temporal research → grant','темпоральное исследование → грант')
edge('e49','product_rev','feedback','money','MODELLED_POTENTIAL',['S011'],'reinvest product revenue','реинвест дохода продуктов')
edge('e50','media_rev','feedback','money','MODELLED_POTENTIAL',['S011'],'reinvest media revenue','реинвест дохода медиа')
edge('e51','grant','feedback','money','MODELLED_POTENTIAL',['S005','S012'],'fund research capacity','финансирование исследовательской мощности')
edge('e52','feedback','research','research','MODELLED_POTENTIAL',['S011'],'reinvest → new research','реинвест → новые исследования')
edge('e53','graduates','school','role','MODELLED_POTENTIAL',['S001','S011'],'graduates become teachers/mentors','выпускники становятся преподавателями')
edge('e54','graduates','research','role','MODELLED_POTENTIAL',['S001','S011'],'graduates continue research','выпускники продолжают исследования')
edge('e55','graduates','uaptech','role','TARGET',['S011'],'engineer pathway','траектория инженера')

FIN = [
 {"id":"F001","line":"DAAT Crystal stated sales","from":"daat","to":"product_rev","payer":"buyer","recipient":"ASRP_entity","gross_amount":35000,"currency":"USD","basis":"10 × $3,500","status":"OWNER_STATED_NOT_VERIFIED","evidence":["S010"],"confidence":"LOW","legal_status":"REQUIRES_VERIFICATION","time_horizon":"historical_claim","received":False},
 {"id":"F002","line":"Chocolate stated sales","from":"chocolate","to":"product_rev","payer":"buyer","recipient":"ASRP_entity","gross_amount":3240,"currency":"USD_APPROX","basis":"60 × €50; conversion used in existing valuation","status":"OWNER_STATED_NOT_VERIFIED","evidence":["S010"],"confidence":"LOW","legal_status":"REQUIRES_VERIFICATION","time_horizon":"historical_claim","received":False},
 {"id":"F003","line":"Course fees","from":"school","to":"course_rev","payer":"student","recipient":"ASRP_entity","gross_amount":None,"currency":"USD","basis":"price and paid enrolment count not located","status":"MODELLED_POTENTIAL","evidence":["S001","S002"],"confidence":"LOW","legal_status":"REQUIRES_OFFER_AND_RECEIPTS","time_horizon":"year_1","received":False},
 {"id":"F004","line":"Neurointerface dealer commission","from":"neuro","to":"dealer_rev","payer":"vendor","recipient":"ASRP_entity","gross_amount":None,"currency":"USD","basis":"percentage and executed agreement unknown","status":"UNKNOWN","evidence":["S003","S004","S013"],"confidence":"NONE","legal_status":"NO_EXECUTED_CONTRACT_EVIDENCED","time_horizon":"future","received":False},
 {"id":"F005","line":"Sleep partner affiliate commission","from":"sleep","to":"dealer_rev","payer":"merchant","recipient":"ASRP_entity","gross_amount":None,"currency":"USD","basis":"affiliate terms not located","status":"UNKNOWN","evidence":["S013"],"confidence":"NONE","legal_status":"TERMS_NOT_LOCATED","time_horizon":"future","received":False},
 {"id":"F006","line":"Media CPM/CPC/video/sponsorship","from":"media","to":"media_rev","payer":"advertiser/platform","recipient":"ASRP_entity","gross_amount":None,"currency":"USD","basis":"model requires traffic, rate cards and platform eligibility","status":"MODELLED_POTENTIAL","evidence":["S008"],"confidence":"LOW","legal_status":"REQUIRES_PLATFORM_AND_CONTRACT_DATA","time_horizon":"year_1","received":False},
 {"id":"F007","line":"ASRP.science APC/subscription","from":"science","to":"apc_rev","payer":"author/institution","recipient":"journal_entity","gross_amount":None,"currency":"USD","basis":"official price list and payment records not located","status":"MODELLED_POTENTIAL","evidence":["S009","S011"],"confidence":"LOW","legal_status":"REQUIRES_JOURNAL_TERMS","time_horizon":"year_1","received":False},
 {"id":"F008","line":"Funding participation expected value","from":"grant","to":"research","payer":"funder","recipient":"ASRP_entity","gross_amount":371824,"currency":"USD","basis":"probability-weighted model; 12 submissions, 0 awards calibration","status":"MODELLED_POTENTIAL","evidence":["S005","S012"],"confidence":"MEDIUM","legal_status":"APPLICATIONS_NOT_AWARDS","time_horizon":"12_24_months","received":False},
 {"id":"F009","line":"UAP/defence programme target","from":"tender","to":"contract_rev","payer":"government/prime","recipient":"ASRP_entity","gross_amount_low":5000000,"gross_amount_high":25000000,"currency":"USD","basis":"target envelope per programme","status":"TARGET","evidence":["S005","S011"],"confidence":"LOW","legal_status":"NO_AWARDED_CONTRACT_EVIDENCED","time_horizon":"future","received":False},
 {"id":"F010","line":"ASRP.shop year-one scenarios","from":"market","to":"product_rev","gross_amount_low":61440,"gross_amount_base":190800,"gross_amount_high":595200,"currency":"USD","basis":"existing store model scenarios; not realized sales","status":"MODELLED_POTENTIAL","evidence":["S011"],"confidence":"LOW","legal_status":"REQUIRES_STORE_AND_UNIT_ECONOMICS","time_horizon":"year_1","received":False},
]

CLAIMS = [
 {"id":"C001","claim":"Course exact title exists in course.yaml","status":"VERIFIED_REPOSITORY_EVIDENCE","evidence":["S001"]},
 {"id":"C002","claim":"Course is draft and publication not authorized","status":"VERIFIED_REPOSITORY_EVIDENCE","evidence":["S002"]},
 {"id":"C003","claim":"Executed Neiry/dealer contract exists","status":"NOT_EVIDENCED","evidence":["S003","S004"]},
 {"id":"C004","claim":"Affiliate/referral commission percentage","status":"UNKNOWN","evidence":["S013"]},
 {"id":"C005","claim":"DAAT sales total $35,000","status":"OWNER_STATED_NOT_VERIFIED","evidence":["S010"]},
 {"id":"C006","claim":"Chocolate sales total approximately $3,240","status":"OWNER_STATED_NOT_VERIFIED","evidence":["S010"]},
 {"id":"C007","claim":"DARPA requested amounts are received income","status":"FALSE_BY_LEDGER_STATUS","evidence":["S005"]},
 {"id":"C008","claim":"Interactive 3D map exists in previous release","status":"FALSE","evidence":["S011"]},
]

DATASET = {"schema":"asrp.money_engine.v2","generated_at":"2026-12-02","status":"GATE_2_GRAPH_BASELINE","languages":["en","ru"],"nodes":N,"edges":E,"contours":[
 {"id":1,"en":"School → neurodata → publication → media → students","ru":"Школа → нейроданные → публикация → медиа → студенты","status":"MODELLED_POTENTIAL","edge_ids":["e03","e10","e13","e16","e18","e20","e21","e22"]},
 {"id":2,"en":"DAAT crystal → certified censor (expert reviewer) → certification → sale → referral","ru":"Кристалл DAAT → сертифицированный цензор (эксперт) → сертификация → продажа → рефералка","status":"OWNER_STATED_NOT_VERIFIED","edge_ids":["e25","e27","e28","e29"]},
 {"id":3,"en":"Journal → APC → news → course → product","ru":"Журнал → APC → новость → курс → продукт","status":"MODELLED_POTENTIAL","edge_ids":["e18","e19","e20","e35","e36","e33"]},
 {"id":4,"en":"Media → affiliate → partner products → ASRP.market","ru":"Медиа → партнёрка → товары партнёров → ASRP.market","status":"MODELLED_POTENTIAL","edge_ids":["e02","e12","e31","e34"]},
 {"id":5,"en":"Dreams → GMS → GFS → forecast → rewards","ru":"Сны → GMS → GFS → прогноз → награды","status":"CONCEPT","edge_ids":["e14","e16","e41","e42","e43","e44"]},
 {"id":6,"en":"UAP → training → certification → contract","ru":"UAP → обучение → сертификация → контракт","status":"TARGET","edge_ids":["e06","e26","e39","e40"]},
 {"id":7,"en":"Consciousness economy → NFT/Kapusta/exchange","ru":"Экономика сознания → NFT/Капуста/биржа","status":"CONCEPT","edge_ids":["e43","e45","e46"]},
 {"id":8,"en":"Grants → research → publications → new grants","ru":"Гранты → исследования → публикации → новые гранты","status":"MODELLED_POTENTIAL","edge_ids":["e37","e38","e18","e51","e52"]},
],"financial_lenses":["verified_received","owner_stated_not_verified","unit_economics","potential_forecast","funding_expected_value","capitalization","research_cost"],"quality_notes":["The graph is evidence-linked but not a legal opinion.","Unknown commission rates are intentionally null.","No future or target amount is added to realized sales."]}

# Color/status vocabulary is shared by SVG and interactive view.
COLORS={"VERIFIED_REPOSITORY_EVIDENCE":"#34d399","VERIFIED_PUBLIC_ASSET":"#34d399","PUBLIC_SOURCE":"#38bdf8","MODELLED_POTENTIAL":"#818cf8","OWNER_STATED_NOT_VERIFIED":"#94a3b8","TARGET":"#38bdf8","CONCEPT":"#818cf8","UNKNOWN":"#94a3b8","REQUIRES_VERIFICATION":"#94a3b8","PUBLIC_SOURCE_UNRETRIEVED":"#94a3b8"}

def write_json():
    (DATA/'money_engine_v2.json').write_text(json.dumps(DATASET,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (DATA/'money_engine_sources.json').write_text(json.dumps({"schema":"asrp.money_engine.sources.v1","sources":SOURCES},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (DATA/'money_engine_financial_edges.json').write_text(json.dumps({"schema":"asrp.money_engine.financial_edges.v1","edges":FIN},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (INTERACTIVE/'money_engine_financial_edges.json').write_text(json.dumps({"schema":"asrp.money_engine.financial_edges.v1","edges":FIN},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (DATA/'money_engine_claims.json').write_text(json.dumps({"schema":"asrp.money_engine.claims.v1","claims":CLAIMS},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def html_app():
    payload=json.dumps(DATASET,ensure_ascii=False,separators=(',',':'))
    source_payload=json.dumps(SOURCES,ensure_ascii=False,separators=(',',':'))
    (INTERACTIVE/'index.html').write_text('''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ASRP Money Engine v2</title><link rel="stylesheet" href="styles.css"></head><body><header><div><div class="kicker">ASRP · EVIDENCE GRAPH</div><h1 id="title">ASRP Money Engine</h1><p id="subtitle">Interactive financial, research and data-flow map</p></div><div class="actions"><button id="lang">RU</button><button id="pause">Pause</button><button id="reset">Reset view</button></div></header><main><aside class="panel left"><h2>Contours</h2><div id="contours"></div><button id="all-nodes" class="contour">Show all graph nodes</button><h2>Flow layers</h2><label><input type="checkbox" data-flow="all" checked> All flows</label><label><input type="checkbox" data-flow="money" checked> Money</label><label><input type="checkbox" data-flow="data" checked> Data</label><label><input type="checkbox" data-flow="attention" checked> Attention</label><label><input type="checkbox" data-flow="education" checked> Education</label><label><input type="checkbox" data-flow="research" checked> Research</label><label><input type="checkbox" data-flow="credential" checked> Credentials</label><label><input type="checkbox" data-flow="product" checked> Products</label><label><input type="checkbox" data-flow="legal" checked> Legal</label><label><input type="checkbox" data-flow="market" checked> Market</label><label><input type="checkbox" data-flow="role" checked> Roles</label><div class="legend"><span class="live"></span> verified/repository<br><span class="model"></span> modelled potential<br><span class="target"></span> target<br><span class="unknown"></span> unknown</div></aside><section id="viewport"><canvas id="glcanvas" aria-label="Interactive 3D ASRP ecosystem graph"></canvas><div id="labels"></div><div id="webgl-fallback" hidden>WebGL is unavailable. Use the static SVG fallback below.</div><div class="hint">Drag to orbit · wheel to zoom · click a node for evidence</div></section><aside class="panel right"><div id="detail"><h2>Select a node</h2><p>Every node is linked to evidence, status and financial lines.</p></div></aside></main><script id="graph-data" type="application/json">''' + payload + '''</script><script id="source-data" type="application/json">''' + source_payload + '''</script><script src="app.js"></script></body></html>\n''',encoding='utf-8')
    app_template = ROOT / 'tools' / 'money_engine_app.js'
    css_template = ROOT / 'tools' / 'money_engine_app.css'
    (INTERACTIVE/'app.js').write_text((app_template.read_text(encoding='utf-8') if app_template.exists() else APP_JS),encoding='utf-8')
    (INTERACTIVE/'styles.css').write_text((css_template.read_text(encoding='utf-8') if css_template.exists() else APP_CSS),encoding='utf-8')

APP_JS=r'''const DATA=JSON.parse(document.getElementById('graph-data').textContent);let lang='en',paused=false,zoom=1,rx=0,ry=0,drag=null;const nodeBy=Object.fromEntries(DATA.nodes.map(n=>[n.id,n])),edgeBy=Object.fromEntries(DATA.edges.map(e=>[e.id,e]));const scene=document.querySelector('#scene'),nodesEl=document.querySelector('#nodes'),edges=document.querySelector('#edges'),detail=document.querySelector('#detail');
const colors={VERIFIED_REPOSITORY_EVIDENCE:'#34d399',VERIFIED_PUBLIC_ASSET:'#34d399',PUBLIC_SOURCE:'#38bdf8',MODELLED_POTENTIAL:'#818cf8',OWNER_STATED_NOT_VERIFIED:'#94a3b8',TARGET:'#38bdf8',CONCEPT:'#818cf8',UNKNOWN:'#94a3b8',REQUIRES_VERIFICATION:'#94a3b8',PUBLIC_SOURCE_UNRETRIEVED:'#94a3b8'};
const tx=n=>n['label_'+lang],detailTx=n=>n['detail_'+lang];
function renderContours(){document.querySelector('#contours').innerHTML=DATA.contours.map(c=>`<button class="contour" data-c="${c.id}"><i style="background:${colors[c.status]||'#e8eef8'}"></i>${c[lang]}</button>`).join('');document.querySelectorAll('.contour').forEach(b=>b.onclick=()=>highlight(DATA.contours.find(c=>c.id==b.dataset.c).edge_ids));}
function render(){nodesEl.innerHTML='';edges.innerHTML='';const W=1000,H=700;edges.setAttribute('viewBox',`0 0 ${W} ${H}`);const visible=new Set();const flowControls=[...document.querySelectorAll('[data-flow]')];const allControl=flowControls.find(x=>x.dataset.flow==='all');flowControls.forEach(x=>{if(x.checked)visible.add(x.dataset.flow)});for(const e of DATA.edges){if(!visible.has('all')&&!visible.has(e.flow_type))continue;const a=nodeBy[e.from],b=nodeBy[e.to];if(!a||!b)continue;const x1=500+a.x*35,y1=350+a.y*30,x2=500+b.x*35,y2=350+b.y*30;const line=document.createElementNS('http://www.w3.org/2000/svg','line');line.setAttribute('x1',x1);line.setAttribute('y1',y1);line.setAttribute('x2',x2);line.setAttribute('y2',y2);line.dataset.edge=e.id;line.classList.add('edge',e.flow_type);line.style.stroke=colors[e.status]||'#a5b4ce';edges.appendChild(line);const p=document.createElementNS('http://www.w3.org/2000/svg','circle');p.setAttribute('r','4');p.setAttribute('fill',colors[e.status]||'#e8eef8');p.classList.add('particle');const anim=document.createElementNS('http://www.w3.org/2000/svg','animateMotion');anim.setAttribute('dur',`${2.5+(e.id.charCodeAt(2)%5)/2}s`);anim.setAttribute('repeatCount','indefinite');anim.setAttribute('path',`M${x1},${y1} L${x2},${y2}`);p.appendChild(anim);edges.appendChild(p);}
for(const n of DATA.nodes){const el=document.createElement('button');el.className='node '+n.group;el.dataset.id=n.id;el.style.left=`${500+n.x*35}px`;el.style.top=`${350+n.y*30}px`;el.style.transform=`translate(-50%,-50%) translateZ(${n.z*18}px)`;el.style.setProperty('--node-color',colors[n.status]||'#e8eef8');el.innerHTML=`<span class="node-title">${tx(n)}</span><span class="node-status">${n.status.replaceAll('_',' ')}</span>`;el.onclick=()=>show(n);nodesEl.appendChild(el);}}
function show(n){detail.innerHTML=`<div class="status" style="color:${colors[n.status]||'#e8eef8'}">${n.status.replaceAll('_',' ')}</div><h2>${tx(n)}</h2><p>${detailTx(n)||''}</p><h3>Revenue lines</h3><ul>${(n.revenue_lines||[]).map(x=>`<li>${x}</li>`).join('')||'<li>None recorded</li>'}</ul><h3>Evidence</h3><ul>${(n.evidence||[]).map(id=>{const s=(window.SOURCES||[]).find(x=>x.id===id);return `<li><code>${id}</code> ${s?s.title:'source record'}</li>`}).join('')||'<li>No source linked</li>'}</ul><p class="warning">Status is not a promise of revenue. Unknown and modelled values remain separate from received cash.</p>`;}
function highlight(ids){document.querySelectorAll('.edge').forEach(x=>x.classList.toggle('selected',ids.includes(x.dataset.edge)));}
function transform(){scene.style.transform=`perspective(1100px) rotateX(${rx}deg) rotateY(${ry}deg) scale(${zoom})`;}
document.querySelectorAll('[data-flow]').forEach(x=>x.onchange=()=>{const allControl=document.querySelector('[data-flow="all"]');if(x.dataset.flow==='all'&&x.checked)document.querySelectorAll('[data-flow]').forEach(y=>y.checked=true);if(x.dataset.flow!=='all'&&!x.checked&&allControl)allControl.checked=false;render();});document.querySelector('#lang').onclick=()=>{lang=lang==='en'?'ru':'en';document.querySelector('#lang').textContent=lang==='en'?'RU':'EN';renderContours();render();};document.querySelector('#pause').onclick=()=>{paused=!paused;document.body.classList.toggle('paused',paused);document.querySelector('#pause').textContent=paused?'Play':'Pause';};document.querySelector('#reset').onclick=()=>{rx=0;ry=0;zoom=1;transform();};document.querySelector('#viewport').onpointerdown=e=>{drag={x:e.clientX,y:e.clientY,rx,ry};document.querySelector('#viewport').setPointerCapture(e.pointerId);};document.querySelector('#viewport').onpointermove=e=>{if(!drag)return;ry=drag.ry+(e.clientX-drag.x)/4;rx=Math.max(-35,Math.min(35,drag.rx-(e.clientY-drag.y)/4));transform();};document.querySelector('#viewport').onpointerup=()=>drag=null;document.querySelector('#viewport').onwheel=e=>{e.preventDefault();zoom=Math.max(.65,Math.min(1.55,zoom-(e.deltaY/120)*.08));transform();};window.SOURCES=JSON.parse(document.getElementById('source-data').textContent);renderContours();render();transform();
'''
APP_CSS=r'''*{box-sizing:border-box}body{margin:0;background:#0b1220;color:#e8eef8;font:16px/1.4 Inter,system-ui,sans-serif;overflow:hidden}header{height:88px;display:flex;justify-content:space-between;align-items:center;padding:16px 24px;border-bottom:1px solid #121e34;background:#0b1220}h1{margin:0;font-size:26px}h2{font-size:18px;margin:0 0 10px}h3{font-size:15px;color:#a5b4ce;margin:18px 0 6px}.kicker{font-size:13px;letter-spacing:.16em;color:#fbbf24;font-weight:800}.actions button,.contour{background:#0f1a2e;border:1px solid #2a3b5e;color:#e8eef8;border-radius:8px;padding:8px 11px;margin-left:6px;cursor:pointer}.actions button:hover,.contour:hover{border-color:#38bdf8}.actions{white-space:nowrap}header p{margin:2px 0 0;color:#a5b4ce}main{height:calc(100vh - 88px);display:grid;grid-template-columns:230px 1fr 280px}.panel{background:#0b1220;padding:18px;border-right:1px solid #121e34;overflow:auto}.panel.right{border-right:0;border-left:1px solid #121e34}.contour{display:block;width:100%;text-align:left;margin:0 0 7px;font-size:14px}.contour i{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:7px}.legend{margin-top:20px;color:#a5b4ce;font-size:13px;line-height:2}.legend span{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:5px}.live{background:#34d399}.model{background:#fbbf24}.target{background:#38bdf8}.unknown{background:#f87171}#viewport{position:relative;overflow:hidden;background:radial-gradient(circle at 50% 45%,#18284a 0,#0b1220 52%,#0b1220 100%);touch-action:none}#viewport:before{content:'';position:absolute;inset:0;background-image:radial-gradient(#a5b4ce 1px,transparent 1px);background-size:43px 43px;opacity:.18}#scene{position:absolute;width:1000px;height:700px;left:50%;top:50%;margin-left:-500px;margin-top:-350px;transform-style:preserve-3d;transition:transform .12s ease-out}#edges{position:absolute;inset:0;width:100%;height:100%;overflow:visible;transform:translateZ(-10px)}.edge{stroke-width:2;stroke-dasharray:8 8;opacity:.55;animation:dash 2.4s linear infinite}.edge.data{stroke-dasharray:3 7}.edge.attention{stroke-width:1.5}.edge.selected{stroke:#e8eef8;stroke-width:4;opacity:1}.particle{opacity:.9}.node{position:absolute;width:156px;min-height:56px;padding:9px 10px;background:linear-gradient(145deg,rgba(35,52,88,.94),rgba(9,15,32,.96));border:1px solid var(--node-color);border-radius:12px;color:#e8eef8;text-align:left;cursor:pointer;transform-style:preserve-3d;box-shadow:0 8px 25px rgba(0,0,0,.32),0 0 16px color-mix(in srgb,var(--node-color) 20%,transparent);transition:box-shadow .2s,background .2s}.node:hover,.node:focus{z-index:20;background:#18284a;box-shadow:0 0 25px var(--node-color)}.node.hub{width:190px;min-height:80px;text-align:center;background:radial-gradient(circle,#2a3b5e,#0f1a2e);border-width:2px}.node-title{display:block;font-weight:800;font-size:15px;line-height:1.15}.node-status{display:block;margin-top:5px;color:var(--node-color);font-size:11px;font-weight:800;letter-spacing:.04em}.hint{position:absolute;bottom:15px;left:50%;transform:translateX(-50%);color:#a5b4ce;font-size:13px;background:#091124cc;padding:7px 12px;border-radius:20px}.status{font-size:12px;letter-spacing:.1em;font-weight:800}.right p,.right li{color:#a5b4ce;font-size:14px}.right ul{padding-left:18px}.warning{border-left:3px solid #fbbf24;padding-left:9px!important;color:#fbbf24!important}.paused *{animation-play-state:paused!important}@media(max-width:1000px){main{grid-template-columns:190px 1fr}.panel.right{position:absolute;right:0;top:88px;bottom:0;width:280px;z-index:30;transform:translateX(100%);transition:transform .2s}.panel.right:focus-within,.panel.right:hover{transform:translateX(0)}}@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.001ms!important;transition:none!important}}
'''

V2_STATUS = {  # word, colour key, glyph kind (shared figure grammar: never colour alone)
    # concept / target use the family's dashed glyph (diagrams_core "plan"); the triangle is reserved for patent
    # applications. Modelled potential keeps an outline diamond, owner-stated the filled "stated" diamond.
    "MODELLED_POTENTIAL": ("modelled potential", "модельный потенциал", "accent2", "modelled"),
    "OWNER_STATED_NOT_VERIFIED": ("owner-stated, not verified", "заявлено, не проверено", "planned", "stated"),
    "CONCEPT": ("concept", "концепция", "planned", "plan"),
    "TARGET": ("target, not awarded", "цель, не присуждено", "planned", "plan"),
}


def v2_glyph(cv, kind, x, y, col):
    """13-unit status glyph at text baseline y (left edge x)."""
    import diagrams_core as core
    if kind == "modelled":
        cv.add("<path d='M%.1f,%.1f l6.5,6.5 l-6.5,6.5 l-6.5,-6.5z' fill='none' stroke='%s' stroke-width='1.8'/>"
               % (x + 6.5, y - 12, col))
    else:
        core.glyph(cv, kind, x, y)
V2_TEXT = {
    "en": {"title": "ASRP money engine: eight money loops by evidence status",
           "sub": "How value is meant to circulate. No loop has produced verified cash yet; each carries its status.",
           "tag": "MONEY ENGINE",
           "foot": "Owner-stated = not verified · modelled = potential · target and concept ≠ received cash. "
                   "Nodes, sources and amounts: the interactive graph (docs/assets/interactive/money-engine)."},
    "ru": {"title": "Денежный двигатель ASRP: восемь денежных контуров по статусу",
           "sub": "Как задумано движение ценности. Ни один контур пока не дал проверенных денег; у каждого свой статус.",
           "tag": "ДЕНЕЖНЫЙ ДВИГАТЕЛЬ",
           "foot": "Заявлено = не проверено · модель = потенциал · цель и концепция ≠ полученные деньги. "
                   "Узлы, источники и суммы — в интерактивном графе (docs/assets/interactive/money-engine)."},
}


def svg_fallback(lang, phone=False):
    """Static stand-in for the interactive graph: the 8 contours of DATASET as rows, each with its status."""
    import svgkit as K
    t = V2_TEXT[lang]
    W = 480 if phone else 1200
    pad = 16 if phone else 24
    rows = DATASET["contours"]
    desc = "%s. %s %s" % (t["title"], t["sub"], " ".join(
        "%d. %s (%s)." % (r["id"], r["en" if lang == "en" else "ru"],
                          V2_STATUS[r["status"]][0 if lang == "en" else 1]) for r in rows))

    def draw(cv):
        y = 34
        cv.add(K.text(pad, y, t["tag"], 15, K.TEAL, "start", 700, 1.5, W - 2 * pad))
        y += 34
        size = 22 if phone else 26
        for ln in K.wrap(t["title"], size, W - 2 * pad, True):
            cv.add(K.text(pad, y, ln, size, K.INK, "start", 700))
            y += size + 6
        for ln in K.wrap(t["sub"], 15 if phone else 17, W - 2 * pad):
            cv.add(K.text(pad, y, ln, 15 if phone else 17, K.MUTED))
            y += 22
        y += 14
        sw = 0 if phone else 300           # status column (desktop)
        for r in rows:
            word = V2_STATUS[r["status"]][0 if lang == "en" else 1]
            col = K.C[V2_STATUS[r["status"]][2]]
            route = r["en" if lang == "en" else "ru"]
            inner = W - 2 * pad - 64 - sw
            lines = K.wrap(route, 17, inner, True)
            h = 20 + 24 * len(lines) + (26 if phone else 0) + 8
            dashed = V2_STATUS[r["status"]][3] == "plan"  # concept / target: dashed card, as in every figure
            cv.add("<rect x='%d' y='%.1f' width='%d' height='%.1f' rx='%d' fill='%s' stroke='%s'%s/>"
                   % (pad, y, W - 2 * pad, h, K.RADIUS, K.PANEL, col if dashed else K.LINE,
                      " stroke-width='1.6' stroke-dasharray='7 5'" if dashed else ""))
            cv.add("<rect x='%d' y='%.1f' width='5' height='%.1f' rx='2' fill='%s'/>" % (pad, y, h, col))
            cv.add("<circle cx='%d' cy='%.1f' r='15' fill='%s' stroke='%s' stroke-width='1.6'/>" % (pad + 34, y + 28, K.BG0, col))
            cv.add(K.text(pad + 34, "%.1f" % (y + 33), str(r["id"]), 15, K.INK, "middle", 800))
            yy = y + 20
            for ln in lines:
                yy += 24
                cv.add(K.text(pad + 62, "%.1f" % (yy - 6), ln, 17, K.INK, "start", 600))
            kind = V2_STATUS[r["status"]][3]
            if phone:
                v2_glyph(cv, kind, pad + 62, yy + 18, col)
                cv.add(K.text(pad + 82, "%.1f" % (yy + 18), word, 15, col, "start", 800, 0, inner - 20))
            else:
                ww = K.text_width(word, 15, True)
                x0 = W - pad - 16 - ww  # start-anchored so the glyph keeps its 7-unit gap in any font
                v2_glyph(cv, kind, x0 - 20, y + 34, col)
                cv.add(K.text("%.1f" % x0, "%.1f" % (y + 34), word, 15, col, "start", 800, 0, sw - 40))
            y += h + 10
        y += 10
        for ln in K.wrap(t["foot"], 15, W - 2 * pad):
            cv.add(K.text(pad, y, ln, 15, K.MUTED))
            y += 21
        return y

    probe = K.Canvas(W, 3000, t["title"], desc)
    H = int(draw(probe) + 8)
    cv = K.Canvas(W, H, t["title"], desc)
    draw(cv)
    return "\n".join(cv.o + ["</svg>\n"])


def write_static_svgs():
    """Desktop + phone static figures (EN/RU) and PNG twins; the interactive app is not touched.

    money-engine-v2.sha256.json records which PNG was rendered from which SVG. Without rsvg-convert (the Pages runner)
    the committed PNG is kept only while both files match that record; otherwise the build stops and writes nothing."""
    import hashlib
    import shutil
    import subprocess

    def sha(data):
        return hashlib.sha256(data).hexdigest()

    rsvg = shutil.which("rsvg-convert")
    record = INFO / "money-engine-v2.sha256.json"
    figures = [(INFO / ("money-engine-v2%s.%s.svg" % ("-mobile" if phone else "", lang)), phone,
                svg_fallback(lang, phone).encode("utf-8")) for lang in ("en", "ru") for phone in (False, True)]
    if not rsvg:
        known = json.loads(record.read_text(encoding="utf-8")) if record.exists() else {}
        for p, _, new in figures:
            png = p.with_suffix(".png")
            if not png.exists() or known.get(p.stem) != {"svg": sha(new), "png": sha(png.read_bytes())}:
                raise SystemExit("rsvg-convert not found and %s has no PNG rendered from the present figure" % p.name)
        for p, _, new in figures:
            p.write_bytes(new)
        print("rsvg-convert not found: figures unchanged, committed PNG files kept")
        return [p for p, _, _ in figures]
    done = {}
    for p, phone, new in figures:
        png = p.with_suffix(".png")
        p.write_bytes(new)
        subprocess.run([rsvg, "-w", "960" if phone else "1200", str(p), "-o", str(png)], check=True)
        done[p.stem] = {"svg": sha(new), "png": sha(png.read_bytes())}
    record.write_text(json.dumps(done, indent=2) + "\n", encoding="utf-8")
    return [p for p, _, _ in figures]


if __name__=='__main__':
    write_json(); html_app(); write_static_svgs()
    print(f'written graph: {len(N)} nodes, {len(E)} edges, {len(FIN)} financial edges, {len(SOURCES)} sources')
