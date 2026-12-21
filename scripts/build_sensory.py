# -*- coding: utf-8 -*-
"""얼굴감각장애(/face/sensory-disorder/) 페이지 생성. 실행: cd scripts && python3 build_sensory.py && python3 apply_nav.py
원장 칼럼 가이드라인(결론 먼저·Q&A·환자용 요약·개인차 고지·Vancouver 참고문헌) 적용.
의료법 제56조 제2항 취지: 치료 효과 단정·타 기관 비교·후기·가격/이벤트 없음. (조문 현행 확인은 law.go.kr 에서 별도 필요)"""
import json, os, re
import build_fees as bf
import build_column as bc
esc = bf.esc
SITE = "https://jeeinclinic.com"
URL = SITE + "/face/sensory-disorder/"
OUT = os.path.join(bf.ROOT, "face", "sensory-disorder", "index.html")

S_SC = ("Smith JH, Cutrer FM. Numbness matters: a clinical review of trigeminal neuropathy. Cephalalgia 2011", "https://doi.org/10.1177/0333102411411203")
S_SP = ("StatPearls. Trigeminal Neuropathy (2024)", "https://www.ncbi.nlm.nih.gov/books/NBK556126/")
S_UG = ("Ugradar S 외. Facial numbness in the ophthalmology clinic. Eye 2020", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7093392")
S_KE = ("Keykha E 외. Therapeutic modalities for iatrogenic late paresthesia (mandibular nerve): SR. Maxillofac Plast Reconstr Surg 2024", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11637152")
S_RE = ("Ren S 외. Acupuncture for somatosensory deficits after stroke: SR and MA. Front Med 2025", "https://doi.org/10.3389/fmed.2025.1504215")
S_BA = ("Baugh RF 외. Clinical practice guideline: Bell's palsy. Otolaryngol Head Neck Surg 2013", "https://pubmed.ncbi.nlm.nih.gov/24189771/")
S_MAYO = ("Mayo Clinic. 뇌졸중 경고 신호 BE FAST", "https://newsnetwork.mayoclinic.org/discussion/recognize-the-sudden-warning-signs-of-stroke-and-be-fast/")

PLEDGE = [
    ("갑자기 생긴 변화인지 먼저 가립니다", "얼굴이 갑자기 저리고 둔해졌는지, 서서히 진행하는지부터 문진과 진찰로 구분합니다."),
    ("의과 확인이 필요하면 먼저 안내합니다", "갑작스러운 한쪽 감각 저하, 말 어눌함, 시야 이상, 점점 심해지는 저림이 있으면 응급실이나 해당 과 진료를 먼저 권해 드립니다."),
    ("치료 방법은 설명 후 정합니다", "침·정안침·전자뜸·부항·약침·봉침·물리치료 중 필요한 방법을 진찰 후 설명드리고, 동의하신 뒤에 진행합니다."),
]

QA = [
    dict(q="얼굴이 저리거나 감각이 둔해지는 이유는 무엇인가요?",
         paras=["얼굴 감각은 주로 삼차신경이 맡으며, 이 신경이 다치거나 눌리거나 염증이 생기면 해당 부위가 저리거나 둔해질 수 있습니다. 원인은 외상, 치과 시술, 감염, 자가면역 질환, 종양, 뇌혈관 문제 등으로 다양합니다.",
                "삼차신경병증은 삼차신경이 지배하는 피부나 점막이 저린 것이 특징이고, 원인이 넓어 진단이 어렵다고 정리됩니다. 아래 표는 원인 후보를 나눈 것이며, 표만으로 원인을 판단할 수는 없습니다."],
         tables=[("얼굴 감각 저하의 원인 후보", ["구분", "예", "함께 확인하는 것"], [
             ["외상·치과 시술", "사랑니 발치, 임플란트, 마취 주사, 턱 수술로 아래턱 쪽 신경이 다친 경우", "시술 시기, 저림이 생긴 시점, 아랫입술·턱·혀 중 어느 부위인지"],
             ["감염", "대상포진(주로 눈·이마 쪽), 라임병 등", "물집, 통증 선행, 눈 증상"],
             ["자가면역·염증 질환", "쇼그렌증후군, 경피증, 다발성경화증 등", "양쪽 저림, 통증 없이 감각만 저하, 구강·눈 건조, 관절 증상"],
             ["뇌혈관·뇌간", "뇌간 경색 등", "갑작스러운 발생, 팔다리 힘 빠짐, 어지럼, 말 어눌함"],
             ["종양", "뇌간·소뇌교각·삼차신경절·해면정맥동 부위 종양, 전이", "점점 넓어지는 저림, 다른 뇌신경 증상"],
             ["원인을 찾지 못한 경우", "특발성", "충분한 평가 뒤에도 원인이 없는 경우"]])],
         after=["외상과 치과 시술 같은 손상이 삼차신경병증 원인의 최대 40%를 차지한다고 보고되며, 원인을 찾지 못한 경우의 약 절반은 치료 없이 회복한다고 정리됩니다."],
         srcs=[S_SP, S_SC]),
    dict(q="얼굴이 저릴 때 어떤 경우에 병원을 먼저 가야 하나요?",
         paras=["갑자기 한쪽 얼굴이 저리거나 처지고 팔다리 힘 빠짐, 말 어눌함, 시야 이상, 균형 소실이 함께 오면 뇌졸중 가능성이 있어 응급실이 먼저입니다. 이 증상은 하나만 있어도 응급 신호입니다."],
         bullets=["갑자기 한쪽 얼굴이 저리거나 처지고, 한쪽 팔에 힘이 빠지거나 말이 어눌해짐 (응급실)",
                  "갑자기 한쪽 눈이 잘 안 보이거나 물체가 둘로 보이고, 균형을 잡기 어려움 (응급실)",
                  "저림이 점점 넓어지거나 심해짐",
                  "외상이 없는데 턱끝이나 아랫입술이 저림",
                  "청력 저하, 눈 감김 이상, 복시처럼 다른 얼굴·뇌신경 증상이 함께 있음",
                  "눈·이마 쪽 저림에 시력 저하나 눈 통증이 함께 있음",
                  "귀나 눈 주변, 이마에 물집이 생기고 따가움이 있음"],
         after=["얼굴 저림이 점점 진행하면 원인이 밝혀지지 않아도 시간이 지난 뒤에 다시 평가해야 한다고 정리됩니다. 안과에 온 얼굴 저림 환자 14명을 보고한 사례 연구도 얼굴 저림을 꼼꼼한 진찰과 추적이 필요한 징후로 보았으나, 한 기관의 소규모 후향 자료여서 얼굴 저림 환자 전체에 그대로 적용되지는 않습니다."],
         srcs=[S_MAYO, S_SC, S_SP, S_UG]),
    dict(q="삼차신경통, 구안와사와는 어떻게 다른가요?",
         paras=["삼차신경통은 몇 초에서 2분 사이의 전기 충격 같은 통증이 반복되고, 삼차신경병증은 지속적인 저림과 둔함이 중심이며, 구안와사는 표정 근육이 약해지는 것이 중심입니다."],
         tables=[("얼굴 신경 질환 비교", ["구분", "주된 증상", "양상"], [
             ["삼차신경통", "찌르는 듯한 심한 통증 발작", "몇 초~2분 동안 전기 충격처럼 갑자기 시작하고 갑자기 끝나며, 감각 저하나 근력 약화는 없는 것이 전형적입니다."],
             ["삼차신경병증(감각 저하)", "저림, 둔함, 화끈거림", "지속적이며 타는 듯하거나 조이는 느낌이 있고 감각 저하, 닿기만 해도 아픈 통증이 함께 있을 수 있습니다."],
             ["구안와사(벨마비)", "한쪽 표정 근육이 약해짐", "한쪽 안면신경이 갑자기 약해져 눈 감김, 입꼬리 움직임에 차이가 생깁니다."]])],
         after=["저림이 중심이면서 통증 발작이 겹치거나, 표정 근육 약화가 함께 있는 경우도 있어 진찰로 구분합니다."],
         links=[("삼차신경통 안내", "/trigeminal-neuralgia/"), ("구안와사 안내", "/facial-palsy/")],
         srcs=[S_SP, S_BA]),
    dict(q="치과 치료 뒤 입술이나 턱이 저린데 저절로 좋아지나요?",
         paras=["치과 시술 뒤 아래턱 신경 쪽 감각 이상은 지켜보면 1~3개월 사이에 저절로 좋아지는 경우가 많다고 정리되지만, 오래 남는 경우도 있어 시술한 치과에 먼저 알리고 경과를 확인해야 합니다."],
         bullets=["위험이 큰 시술: 아래턱 신경(하치조신경)과 혀 신경(설신경)은 사랑니 발치, 임플란트, 마취 주사, 턱 수술에서 손상될 수 있는 신경입니다.",
                  "회복 경과: 감각 이상이 1~3개월 사이 저절로 좋아지는 경우가 많지만, 같은 검토는 치료하지 않고 지나는 달마다 회복 가능성이 줄어든다는 보고도 인용했습니다.",
                  "치료 연구: 레이저 치료, 비타민 B12 복합제, 스테로이드가 회복을 앞당길 수 있다고 보지만, 연구가 작고 비뚤림 위험이 높아 확정할 수 없다고 정리됩니다."],
         after=["이 검토는 7개 무작위 시험(222명)을 분석했으며 결과가 서로 달라 합쳐서 분석하지 못했습니다."],
         srcs=[S_KE, S_SP]),
    dict(q="침 같은 한방 치료가 얼굴 감각 회복에 도움이 되나요?",
         paras=["얼굴 감각 저하 자체에 침을 쓴 연구는 적고 질이 낮아, 침이 감각을 되돌린다고 말할 근거는 아직 부족합니다. 확인된 연구는 치과 시술 뒤 감각 이상과 뇌졸중 뒤 감각 저하에 한정됩니다."],
         bullets=["치과 시술 뒤 감각 이상: 7개 시험(222명) 중 침 계열은 레이저침과 전침이 각 1편이었고, 전침은 촉각 검사는 좋아졌지만 두 점 식별 검사와 치수 검사는 그렇지 않았습니다. 시험들의 비뚤림 위험이 높았습니다.",
                  "뇌졸중 뒤 감각 저하: 57개 시험(4,794명)을 분석한 메타분석에서 침 치료군의 유효율이 대조군보다 높았다고 보고했으나(위험비 1.21), 모두 중국에서 한 시험이고 위약 대조가 없었으며 얼굴만 따로 분석하지 않았습니다.",
                  "따라서 이 연구들을 얼굴 감각 저하 전반에 그대로 적용할 수는 없고, 원인이 되는 질환을 확인하는 것이 먼저입니다."],
         srcs=[S_KE, S_RE]),
    dict(q="지인한의원에서는 어떻게 진료하나요?",
         paras=["지인한의원은 저림이 시작된 시기와 부위, 느낌, 치과 시술·외상·대상포진 이력, 기저 질환을 여쭙고 눈 감김, 표정 근육, 부위별 감각 차이를 진찰합니다.",
                "갑자기 생겼는지, 어떤 느낌(찌릿함, 둔함, 화끈거림)인지, 턱의 움직임과 이마·뺨·턱 부위별 감각 차이까지 자세히 확인합니다.",
                "진찰 결과 응급 확인이나 다른 진료과 확인이 먼저 필요해 보이면 그렇게 안내해 드립니다. 한의 진료가 적합하다고 판단되면 침, 정안침, 전자뜸, 부항, 약침, 봉침, 물리치료 중 환자분의 상태에 맞는 방법을 골라 설명드리며, 이 방법들이 얼굴 감각을 되돌린다는 근거는 앞의 답변처럼 아직 충분하지 않습니다.",
                "침·전자뜸·부항은 저린 부위뿐 아니라 그 부위와 연결된 경락선상의 경혈에도 함께 사용하며, 목·어깨의 긴장도 함께 살핍니다."],
         tables=[("지인한의원의 치료 방법", ["치료", "어떤 치료인가요", "진료 때 확인하는 것"], [
             ["침", "가는 침으로 경혈과 근육을 자극하는 치료. 저린 부위와 연결된 경락선상의 경혈도 함께 선택", "저린 부위와 연결된 경락의 반응, 얼굴·목 근육의 긴장"],
             ["정안침", "경혈과 근육을 자극해 혈류·림프 순환과 표정 근육의 긴장 완화를 돕는 침", "표정 근육의 움직임과 긴장, 좌우 차이"],
             ["전자뜸", "전기 열로 경혈 부위에 따뜻한 자극을 주는 치료. 연기가 나지 않는 방식이며, 침과 같이 경락선상의 경혈에 사용", "감각이 둔한 부위는 열감을 느끼는 정도가 달라 피부 상태와 열감에 대한 반응"],
             ["부항", "부항컵으로 피부를 당겨 경혈과 근육 부위를 자극하는 치료. 경락선상의 부위에 사용", "피부 상태, 멍이 잘 드는지, 복용 중인 약"],
             ["약침", "한약재 추출 성분을 경혈이나 통증 부위에 주입하는 치료", "약재 알레르기 여부, 복용 중인 약"],
             ["봉침", "벌독을 정제한 약액을 주입하는 치료", "시술 전 벌독 반응 검사, 알레르기 병력(알레르기가 있으면 시술이 어려울 수 있음)"],
             ["물리치료", "전기 자극·온열 등 기기를 이용한 보조 치료", "감각이 둔한 부위의 열·자극 반응, 피부 상태"]])],
         after=["치료 반응과 경과는 사람마다 다르며 효과를 미리 단정할 수 없고, 어떤 치료도 설명을 듣고 동의하신 뒤에 진행합니다."],
         links=[("정안침 안내", "/facial-palsy/jeongan/"), ("봉침 안내", "/special/high-dose-bee-venom/"), ("약침 안내", "/treatments/"), ("치료기기 안내", "/special/devices/")],
         srcs=[]),
    dict(q="진료받기 전에 준비하면 좋은 것이 있나요?",
         paras=["저림이 시작된 시기와 부위, 한쪽인지 양쪽인지, 치과 시술·외상·대상포진 이력, 복용 중인 약과 기저 질환을 메모해 오시면 원인 후보를 좁히는 데 도움이 됩니다.",
                "저린 부위는 열감과 통증을 덜 느낄 수 있어, 뜨거운 팩이나 마사지기를 오래 대는 것은 피하시고 피부 상태를 자주 확인해 주세요. 진료 중 다른 진료과 확인이 필요하다고 판단되면 그 이유와 함께 안내해 드립니다."],
         srcs=[]),
]

GENERAL = [
    ("진료 예약은 어떻게 하나요?",
     "전화, 카카오톡 문의, 네이버 예약으로 가능합니다. 진료시간은 평일 9시 30분~20시 30분, 토요일 9시~15시입니다."),
]

SUMMARY5 = [
    "얼굴 감각은 주로 삼차신경이 맡으며, 이 신경이 손상되거나 눌리면 얼굴이 저리거나 둔해질 수 있습니다.",
    "원인은 외상·치과 시술, 감염, 자가면역 질환, 종양, 뇌혈관 문제 등 다양해 원인 확인이 먼저입니다.",
    "갑자기 한쪽 얼굴이 저리고 팔다리 힘 빠짐·말 어눌함·시야 이상이 함께 오면 응급실이 먼저입니다.",
    "저림이 점점 넓어지거나 심해지고 외상 없이 턱끝이 저리면 서둘러 의료기관에서 확인받으셔야 합니다.",
    "한방 치료가 얼굴 감각을 되돌린다는 근거는 아직 부족하며, 지인한의원은 진찰 후 필요한 방법을 설명드리고 동의하신 뒤에 진행합니다.",
]
INDIV = "저림의 원인과 부위, 지속 기간, 기저 질환에 따라 확인할 것과 진료 방향이 달라질 수 있어 진찰 후 방향을 정합니다."
REFS_NOTE = "서식은 Vancouver(저자. 제목. 학술지. 연도;권(호):쪽. DOI. PMID)로 통일했습니다. 6편 중 3편이 2021년 이후 문헌이며, 얼굴 감각 저하에 침을 쓴 연구는 치과 시술 뒤 감각 이상과 뇌졸중 뒤 감각 저하에 한정됩니다."
REFS = [
    dict(name="Numbness matters: a clinical review of trigeminal neuropathy", author="Smith JH, Cutrer FM", journal="Cephalalgia", year="2011",
         doi="10.1177/0333102411411203",
         vancouver="Smith JH, Cutrer FM. Numbness matters: a clinical review of trigeminal neuropathy. Cephalalgia. 2011;31(10):1131-1144. doi:10.1177/0333102411411203."),
    dict(name="Facial numbness in the ophthalmology clinic. A portentous sign", author="Ugradar S, Bonelli L, Rootman D", journal="Eye (London)", year="2020",
         doi="10.1038/s41433-019-0565-1",
         vancouver="Ugradar S, Bonelli L, Rootman D. Facial numbness in the ophthalmology clinic. A portentous sign. Eye (Lond). 2020;34(4):663-668. doi:10.1038/s41433-019-0565-1. PMID: 31471563."),
    dict(name="Trigeminal neuropathy", author="StatPearls", journal="StatPearls Publishing", year="2024",
         url="https://www.ncbi.nlm.nih.gov/books/NBK556126/",
         vancouver="Trigeminal neuropathy. In: StatPearls [Internet]. Treasure Island (FL): StatPearls Publishing; 2024 Jan. PMID: 32310586."),
    dict(name="Therapeutic modalities for iatrogenic late paresthesia in oral tissues innervated by mandibular branch of trigeminal nerve: a systematic review", author="Keykha E, Tahmasebi E, Hadilou M", journal="Maxillofacial Plastic and Reconstructive Surgery", year="2024",
         doi="10.1186/s40902-024-00438-5",
         vancouver="Keykha E, Tahmasebi E, Hadilou M. Therapeutic modalities for iatrogenic late paresthesia in oral tissues innervated by mandibular branch of trigeminal nerve: a systematic review. Maxillofac Plast Reconstr Surg. 2024;46(1):25. doi:10.1186/s40902-024-00438-5. PMID: 39008167."),
    dict(name="Acupuncture for somatosensory deficits after stroke: a systematic review and meta-analysis", author="Ren S, Chen Y, Liu Y, et al.", journal="Frontiers in Medicine", year="2025",
         doi="10.3389/fmed.2025.1504215",
         vancouver="Ren S, Chen Y, Liu Y, Lv Q, Peng J, Song L, et al. Acupuncture for somatosensory deficits after stroke: a systematic review and meta-analysis. Front Med. 2025;12:1504215. doi:10.3389/fmed.2025.1504215."),
    dict(name="Clinical practice guideline: Bell's palsy", author="Baugh RF, Basura GJ, Ishii LE, et al.", journal="Otolaryngology-Head and Neck Surgery", year="2013",
         url="https://pubmed.ncbi.nlm.nih.gov/24189771/",
         vancouver="Baugh RF, Basura GJ, Ishii LE, Schwartz SR, Drumheller CM, Burkholder R, et al. Clinical practice guideline: Bell's palsy. Otolaryngol Head Neck Surg. 2013;149(3 Suppl):S1-27. PMID: 24189771."),
]

LEAD = ("얼굴이 저리거나 감각이 둔해지는 것은 삼차신경의 이상에서 올 수 있으며, 원인이 치과 시술처럼 분명한 경우부터 뇌혈관이나 종양처럼 서둘러 확인해야 하는 경우까지 넓습니다. "
        "그래서 갑자기 생겼는지, 점점 진행하는지, 다른 증상이 함께 있는지부터 가리는 것이 순서이며, 한방 치료는 그 확인 뒤에 진찰로 필요한 방법을 정합니다.")


def build():
    src = open(bf.TEMPLATE, encoding="utf-8").read()
    he = src.index("</head>")
    head = src[:he]
    title = "얼굴감각장애 — 얼굴 저림·감각 저하의 원인과 진료 안내 | 부천 지인한의원"
    desc = "얼굴이 저리거나 감각이 둔해지는 원인 후보와 응급실이 먼저인 신호, 삼차신경통·구안와사와의 차이, 한방 치료 근거의 한계와 진료 방법을 부천 지인한의원이 근거 문헌과 함께 설명합니다."
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(title), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), head, count=1)
    head = head.replace("https://jeeinclinic.com/clinic/parking/", URL)
    head = head.replace("</style>", "  /* SENS:START */" + bf.CSS + bc.EXTRA_CSS + "  /* SENS:END */\n</style>", 1)
    faq_items = [(d["q"], bc.a_text(d["paras"], d.get("bullets", []), d.get("steps", [])) + (" " + " ".join(d["after"]) if d.get("after") else "")) for d in QA] + list(GENERAL)
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_items]}
    mwp = {"@context": "https://schema.org", "@type": "MedicalWebPage", "@id": URL + "#webpage", "url": URL,
           "name": "얼굴감각장애 — 얼굴 저림·감각 저하의 원인과 진료 안내", "inLanguage": "ko",
           "publisher": {"@id": SITE + "/#clinic"}, "isPartOf": {"@id": SITE + "/#website"},
           "about": {"@type": "MedicalCondition", "name": "얼굴감각장애", "alternateName": ["얼굴 저림", "안면 감각 저하", "삼차신경병증", "facial numbness", "trigeminal neuropathy"]},
           "citation": [{"@type": "ScholarlyArticle", "name": r["name"], "author": r["author"], "isPartOf": r["journal"], "datePublished": r["year"],
                         "sameAs": ("https://doi.org/" + r["doi"]) if r.get("doi") else r["url"]} for r in REFS]}
    pledge = "".join("<div><b>%s</b>%s</div>" % (esc(b), esc(t)) for b, t in PLEDGE)
    def qh(i, d):
        h = bc.qa_html(i, d)
        if d.get("links"):
            lk = " · ".join('<a href="%s">%s</a>' % (u, esc(n)) for n, u in d["links"])
            h = h.replace("</div></div></details>", '<p class="memo">자세히 보기 · %s</p></div></div></details>' % lk, 1)
        return h
    qa = "\n  ".join(qh(i, d) for i, d in enumerate(QA))
    gen = "\n  ".join(bf.general_block(i, q, a) for i, (q, a) in enumerate(GENERAL))
    refs = "".join('<li>%s <a href="%s" target="_blank" rel="noopener nofollow">원문</a></li>' % (esc(r["vancouver"]), ("https://doi.org/" + r["doi"]) if r.get("doi") else r["url"]) for r in REFS)
    summ = "".join("<li>%s</li>" % esc(s) for s in SUMMARY5)
    art = """<article>
  <div class="eyebrow">안면부질환 · 얼굴감각장애</div>
  <h1>얼굴 한쪽이 저리고<br><em style="font-style:normal;color:var(--seal)">감각이 둔해졌나요?</em></h1>
  <p class="lead concl">%s</p>
  <figure class="fig" style="margin:0 0 18px"><img src="/images/sensory-disorder-illustration.webp" alt="부천한의원 안면감각장애" width="1200" height="614" loading="lazy" style="width:100%%;height:auto;border-radius:14px;display:block"><figcaption style="font-size:12.5px;color:var(--ink-soft);margin-top:6px;text-align:center">※ 이해를 돕기 위한 일러스트입니다.</figcaption></figure>
  <h2 class="h2b" style="margin-top:26px">진료의 기본 원칙</h2>
  <div class="pledge">%s</div>
  <h2 class="h2b" style="margin-top:30px">얼굴감각장애 Q&amp;A</h2>
  %s
  <h2 class="h2b" style="margin-top:30px">환자를 위한 요약</h2>
  <ol class="sum5">%s</ol>
  <p class="src">%s</p>
  <h2 class="h2b" style="margin-top:34px">자주 묻는 질문</h2>
  %s
  <h2 class="h2b" style="margin-top:30px">참고문헌</h2>
  <p class="src" style="margin-top:0">%s</p>
  <ol class="refs">%s</ol>
  <p class="src">※ 이 글은 일반적인 의학 정보이며 개인의 진단·치료를 대신하지 않습니다. 정확한 진단과 치료는 진찰 후 의료진과 상담하세요.</p>
  <div class="ctas">
    <a class="c-call" href="tel:0507-1387-2933">📞 0507-1387-2933</a>
    <a class="c-kakao" href="https://pf.kakao.com/_xmxhmpxj/chat" target="_blank" rel="noopener">💬 카카오톡 문의</a>
    <a class="c-naver" href="https://booking.naver.com/booking/13/bizes/185044" target="_blank" rel="noopener">네이버 예약</a>
  </div>
  <h2>안면부 관련 다른 안내</h2>
  <div class="sib"><a href="/face/cheekbone-pain/">광대통증</a><a href="/face/periorbital-pain/">눈주위통증</a><a href="/face/asymmetry/">안면비대칭</a><a href="/face/sensory-disorder/" aria-current="page">얼굴감각장애</a><a href="/facial-palsy/">구안와사</a><a href="/trigeminal-neuralgia/">삼차신경통</a></div>
</article>""" % (esc(LEAD), pledge, qa, summ, esc(INDIV), gen, esc(REFS_NOTE), refs)
    rest = src[he + len("</head>"):]
    a0, a1 = rest.index("<article>"), rest.index("</article>") + len("</article>")
    page = head + "</head>" + rest[:a0] + art + rest[a1:]
    ld = "".join('<script type="application/ld+json">%s</script>\n' % json.dumps(x, ensure_ascii=False) for x in (mwp, faq))
    page = page.replace("</head>", ld + "</head>", 1)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(page)
    sm = os.path.join(bf.ROOT, "sitemap.xml")
    s = open(sm, encoding="utf-8").read()
    if URL not in s:
        s = s.replace("</urlset>", "<url><loc>%s</loc></url>\n</urlset>" % URL)
        open(sm, "w", encoding="utf-8").write(s)
    print("written", OUT)


if __name__ == "__main__":
    build()
