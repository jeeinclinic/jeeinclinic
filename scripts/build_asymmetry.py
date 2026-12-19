# -*- coding: utf-8 -*-
"""안면비대칭(/face/asymmetry/) 페이지 생성. 실행: cd scripts && python3 build_asymmetry.py && python3 apply_nav.py
원장 칼럼 가이드라인(결론 먼저·Q&A·환자용 요약·개인차 고지·Vancouver 참고문헌) 적용.
의료법 제56조 제2항 취지: 치료 효과 단정·타 기관 비교·후기·가격/이벤트 없음. (조문 현행 확인은 law.go.kr 에서 별도 필요)"""
import json, os, re
import build_fees as bf
import build_column as bc
esc = bf.esc
SITE = "https://jeeinclinic.com"
URL = SITE + "/face/asymmetry/"
OUT = os.path.join(bf.ROOT, "face", "asymmetry", "index.html")

PLEDGE = [
    ("갑자기 생긴 변화인지 먼저 가립니다", "서서히 생긴 비대칭인지, 갑자기 한쪽이 처진 것인지부터 문진과 진찰로 구분합니다."),
    ("의과 확인이 필요하면 안내합니다", "응급 신호가 있거나 신경 증상이 의심되면 응급실이나 해당 과 진료를 먼저 권해 드립니다."),
    ("치료 방법은 설명 후 정합니다", "침·정안침·추나·전자뜸·부항·약침·봉침·물리치료 중 필요한 방법을 진찰 후 설명드리고, 동의하신 뒤에 진행합니다."),
]

QA = [
    dict(q="얼굴 좌우가 다른 것은 병인가요?",
         paras=["얼굴 좌우가 조금씩 다른 것은 대부분의 사람에게 있는 흔한 현상입니다. 좌우가 완전히 같은 얼굴은 드물고, 약한 비대칭은 본인도 주변 사람도 잘 알아채지 못한다고 정리됩니다.",
                "다만 어디까지가 정상인지의 경계는 주관적입니다. 병원을 찾은 환자를 대상으로 한 연구에서는 임상적으로 확인된 비대칭이 미국 12~37%, 벨기에 23%, 홍콩 21%로 보고되었고, 골격이 4mm 이상 어긋나면 눈에 띄는 경우가 많다고 정리됩니다. 이전보다 달라졌거나 불편하다면 원인을 확인해 볼 만합니다."],
         srcs=[("Thiesen G 외. Facial asymmetry: a current review. Dental Press J Orthod 2015", "https://pubmed.ncbi.nlm.nih.gov/26691977/"),
               ("Chojdak-Łukasiewicz J, Paradowski B. Facial asymmetry. Symmetry 2022", "https://doi.org/10.3390/sym14040737")]),
    dict(q="얼굴 비대칭은 어디에서 오나요?",
         paras=["뼈와 치아, 턱관절과 씹는 근육, 표정 근육과 신경, 목과 자세 중 어디에서 오는지에 따라 구분합니다. 성장 중에 서서히 생기는 경우는 원인을 알 수 없는 경우가 많습니다.",
                "원인은 태어날 때부터 있는 것, 외상이나 질환으로 생긴 것, 성장 중에 생긴 것으로 나뉩니다. 아래 표는 진료 때 먼저 확인하는 기준을 간단히 정리한 것이며, 표만으로 원인을 판단할 수는 없습니다."],
         tables=[("얼굴 비대칭 원인 후보와 확인하는 것", ["구분", "자주 보는 양상", "함께 확인하는 것"], [
             ["뼈·치아(골격)", "성장기부터 서서히 있었고 턱끝이 한쪽으로 치우쳐 보임", "치아 맞물림, 치과 치료 이력, 어릴 때 사진"],
             ["턱관절·씹는 근육", "한쪽으로 씹는 습관, 입을 벌릴 때 턱이 한쪽으로 휘는 느낌", "턱 소리, 입 벌림 정도, 한쪽 볼·관자 근육의 긴장"],
             ["표정 근육·안면신경", "웃거나 찡그릴 때 좌우 차이가 두드러지거나, 갑자기 한쪽이 처짐", "눈 감김, 이마 주름, 입꼬리 움직임, 시작 시점"],
             ["목·자세", "고개를 한쪽으로 기울이는 습관, 어깨 높이 차이", "목·어깨 긴장, 수면 자세, 오래 앉는 자세"]])],
         srcs=[("Thiesen G 외. Facial asymmetry: a current review. Dental Press J Orthod 2015", "https://pubmed.ncbi.nlm.nih.gov/26691977/"),
               ("Chojdak-Łukasiewicz J, Paradowski B. Facial asymmetry. Symmetry 2022", "https://doi.org/10.3390/sym14040737")]),
    dict(q="한쪽으로 씹거나 턱관절이 안 좋으면 비대칭이 생기나요?",
         paras=["한쪽 턱관절 질환이 있는 사람에서 턱끝이 한쪽으로 치우친 정도가 더 크다는 연관성이 보고되었지만, 원인과 결과의 방향은 확정되지 않았습니다. 이 분석에서 근거의 확실성은 낮았습니다.",
                "횡단 연구 7편(621명, 턱관절 질환 345명·대조군 276명)을 합친 2020년 분석에서 턱끝 치우침은 한쪽 턱관절 질환군이 대조군보다 컸습니다. 하악 비대칭과 턱관절 질환의 관련성을 본 2021년 체계적 문헌고찰(11편)도 관련 가능성을 시사했으나, 편향 위험이 높고 인과관계는 확립되지 않았다고 정리했습니다. 한쪽으로 씹거나 한쪽으로 자는 습관이 비대칭을 만든다는 가설은 잘 설계된 장기 연구가 없어 과학적으로 검증되었다고 하기 어렵습니다."],
         srcs=[("Carvalho Marques FB 외. TMD and facial asymmetry: SR and MA. Orthod Craniofac Res 2020", "https://doi.org/10.1111/ocr.12404"),
               ("Alqhtani N 외. Mandibular asymmetries and TMD: SR. J Int Soc Prev Community Dent 2021", "https://doi.org/10.4103/jispcd.JISPCD_130_21"),
               ("Thiesen G 외. Facial asymmetry: a current review. Dental Press J Orthod 2015", "https://pubmed.ncbi.nlm.nih.gov/26691977/")]),
    dict(q="척추나 턱관절의 불균형이 얼굴 모양에 영향을 주면 어떻게 진료하나요?",
         paras=["지인한의원은 척추와 턱관절의 좌우 균형이 얼굴 좌우가 달라 보이는 모습과 이어져 있다고 판단되는 경우, 그 균형을 함께 살피고 조절하는 방향으로 진료합니다.",
                "얼굴만 따로 보지 않고 턱관절의 움직임, 목과 척추의 정렬, 어깨 높이, 씹는 근육의 긴장을 함께 진찰합니다. 표정 근육과 얼굴 근육의 긴장은 정안침으로, 목·턱관절·척추의 구조적 균형은 추나로 살피고, 침·전자뜸·부항은 연결된 경락선상에 함께 사용합니다.",
                "이 방향은 뼈 모양 자체를 바꾸는 것이 아니라 근육의 긴장과 관절·척추의 균형을 조절하는 것입니다. 턱관절 질환과 턱끝 치우침의 연관성은 보고되었지만 근거의 확실성이 낮고, 척추와 얼굴 비대칭의 관계는 이 페이지의 참고문헌에서 다루지 못했으므로 효과를 단정할 수 없으며 사람마다 다릅니다."],
         bullets=["턱관절: 입 벌림과 턱의 움직임, 씹는 습관, 턱 소리",
                  "척추·목: 정렬과 움직임, 어깨 높이의 차이",
                  "얼굴 근육: 표정 근육과 씹는 근육의 긴장, 좌우 차이"],
         srcs=[("Carvalho Marques FB 외. TMD and facial asymmetry: SR and MA. Orthod Craniofac Res 2020", "https://doi.org/10.1111/ocr.12404"),
               ("Alqhtani N 외. Mandibular asymmetries and TMD: SR. J Int Soc Prev Community Dent 2021", "https://doi.org/10.4103/jispcd.JISPCD_130_21")]),
    dict(q="갑자기 한쪽 얼굴이 처졌다면 어떻게 하나요?",
         paras=["갑자기 한쪽 얼굴이 처지거나 잘 움직이지 않으면, 서서히 생긴 비대칭과 구별해 가능한 한 빨리 진료받으셔야 합니다. 팔다리에 힘이 빠지거나 말이 어눌해지면 응급실이 먼저입니다.",
                "구안와사(벨마비)는 한쪽 안면신경이 갑자기 약해지거나 마비되는 질환이며, 진료 지침은 새로운 신경 증상이 생기거나 악화되면 다시 평가하거나 전문의에게 보내도록 권합니다. 구안와사는 지인한의원 구안와사 안내 페이지에서 따로 설명하고 있습니다."],
         bullets=["갑자기 한쪽 입꼬리나 얼굴이 처지고 팔다리에 힘이 빠지거나 말이 어눌해짐 (응급실)",
                  "갑작스러운 심한 두통, 시야 이상, 물체가 둘로 보임",
                  "귀 주변에 물집이 생기고 청력이 떨어지거나 어지러움이 함께 있음",
                  "얼굴이나 턱을 다치거나 부딪친 뒤 생긴 변화",
                  "한쪽 얼굴이 점점 꺼지거나 커지고 멍울이 만져짐",
                  "이가 맞물리지 않거나 입이 잘 벌어지지 않게 됨 (치과 진료 우선)"],
         after=["이 목록은 일반적인 안내이며, 판단이 서지 않으면 먼저 의료기관에서 확인받으시는 것이 안전합니다."],
         links=[("구안와사 안내", "/facial-palsy/"), ("구안와사 응급 신호", "/facial-palsy/warning-signs/")],
         srcs=[("Baugh RF 외. Clinical practice guideline: Bell's palsy. Otolaryngol Head Neck Surg 2013", "https://pubmed.ncbi.nlm.nih.gov/24189771/")]),
    dict(q="지인한의원에서는 어떻게 진료하나요?",
         paras=["먼저 비대칭이 언제부터 있었고 갑자기 생겼는지, 씹는 쪽과 자는 자세, 턱 소리, 외상·치과 치료 이력을 자세히 여쭙니다. 그다음 얼굴 중심선, 턱의 움직임, 표정 근육, 목과 어깨 균형을 진찰합니다.",
                "진찰 결과 응급 확인이나 다른 진료과 확인이 먼저 필요해 보이면 그렇게 안내해 드립니다. 한의 진료가 적합하다고 판단되면 침, 정안침, 추나, 전자뜸, 부항, 약침, 봉침, 물리치료 중 환자분의 상태에 맞는 방법을 골라 설명드리며, 이 치료를 모두 한꺼번에 하는 것은 아닙니다.",
                "한의학에서는 얼굴이 비대칭이라고 얼굴에만 치료하지 않습니다. 침·전자뜸·부항은 아픈 부위나 긴장된 부위뿐 아니라 그 부위와 연결된 경락선상의 경혈에도 함께 사용하며, 목·어깨·척추 쪽의 균형도 함께 살핍니다."],
         tables=[("지인한의원의 치료 방법", ["치료", "어떤 치료인가요", "진료 때 확인하는 것"], [
             ["침", "가는 침으로 경혈과 근육을 자극하는 치료. 긴장된 부위와 연결된 경락선상의 경혈도 함께 선택", "얼굴·턱 근육과 목·어깨의 긴장 정도, 연결된 경락의 반응"],
             ["정안침", "경혈과 근육을 자극해 혈류·림프 순환과 표정 근육의 긴장 완화를 돕는 침", "표정 근육의 움직임과 긴장, 좌우 차이가 두드러지는 때"],
             ["추나", "한의사가 손으로 척추와 관절, 근육의 구조적 균형을 살피고 조절하는 수기 치료", "목·턱관절·척추의 움직임과 정렬, 통증과 감각 이상 여부, 외상 이력"],
             ["전자뜸", "전기 열로 경혈 부위에 따뜻한 자극을 주는 치료. 연기가 나지 않는 방식이며, 침과 같이 경락선상의 경혈에 사용", "열감에 대한 반응, 피부 상태, 사용할 경혈의 위치"],
             ["부항", "부항컵으로 피부를 당겨 경혈과 근육 부위를 자극하는 치료. 경락선상의 부위에 사용", "피부 상태, 멍이 잘 드는지, 복용 중인 약"],
             ["약침", "한약재 추출 성분을 경혈이나 통증 부위에 주입하는 치료", "약재 알레르기 여부, 복용 중인 약"],
             ["봉침", "벌독을 정제한 약액을 주입하는 치료", "시술 전 벌독 반응 검사, 알레르기 병력(알레르기가 있으면 시술이 어려울 수 있음)"],
             ["물리치료", "전기 자극·온열 등 기기를 이용한 보조 치료", "통증 양상, 피부 상태, 기기 사용에 주의할 점"]])],
         after=["추나를 근골격계 질환에 적용한 무작위 대조 시험 66편(6,170명)을 분석한 2017년 연구는 통증 감소에 대한 의미 있는 근거를 보고했지만, 연구의 질이 낮아 효과를 확정하기에는 근거가 충분하지 않다고 정리했습니다. 이 연구는 근골격계 통증과 기능을 대상으로 했으며 얼굴 모양의 변화를 다룬 것은 아닙니다.",
                "치료 반응과 경과는 사람마다 다르며 효과를 미리 단정할 수 없고, 어떤 치료도 설명을 듣고 동의하신 뒤에 진행합니다."],
         links=[("정안침 안내", "/facial-palsy/jeongan/"), ("봉침 안내", "/special/high-dose-bee-venom/"), ("약침 안내", "/treatments/"), ("치료기기 안내", "/special/devices/")],
         srcs=[("Lee NW 외. Chuna (or Tuina) manual therapy for musculoskeletal disorders. Evid Based Complement Alternat Med 2017", "https://pubmed.ncbi.nlm.nih.gov/29441114/")]),
    dict(q="진료받기 전에 준비하면 좋은 것이 있나요?",
         paras=["비대칭이 처음 눈에 띈 시기, 예전과 비교할 정면 사진, 주로 씹는 쪽과 자는 자세, 턱 소리나 통증을 메모해 오시면 원인 후보를 좁히는 데 도움이 됩니다. 치과 치료 이력도 알려 주세요.",
                "비대칭이 걱정되더라도 얼굴을 억지로 누르거나 당기는 자가 교정은 피하시고, 진료 중 다른 진료과 확인이 필요하다고 판단되면 그 이유와 함께 안내해 드립니다."],
         srcs=[]),
]

GENERAL = [
    ("진료 예약은 어떻게 하나요?",
     "전화, 카카오톡 문의, 네이버 예약으로 가능합니다. 진료시간은 평일 9시 30분~20시 30분, 토요일 9시~15시입니다."),
]

SUMMARY5 = [
    "얼굴 좌우가 조금 다른 것은 대부분의 사람에게 있는 흔한 현상입니다.",
    "비대칭은 뼈·치아, 턱관절과 씹는 근육, 표정 근육과 신경, 목과 자세 중 여러 곳에서 올 수 있습니다.",
    "턱관절 질환과 비대칭의 관련성은 보고되었지만, 원인과 결과의 방향은 확정되지 않았습니다.",
    "갑자기 한쪽 얼굴이 처지거나 팔다리 힘 빠짐·말 어눌함이 있으면 응급실이 먼저입니다.",
    "척추·턱관절의 균형을 함께 살펴 얼굴 좌우가 달라 보이는 부분을 조절하는 방향으로 진료하며, 방법은 설명드리고 동의하신 뒤에 진행합니다.",
]
INDIV = "비대칭의 원인과 정도, 지속 기간, 나이에 따라 진료 방향과 경과가 달라질 수 있어 진찰 후 방향을 정합니다."
REFS_NOTE = "서식은 Vancouver(저자. 제목. 학술지. 연도;권(호):쪽. DOI)로 통일했습니다. 6편 중 2편이 2021년 이후 문헌입니다. 각 논문은 PubMed·PMC·학술지 페이지에서 서지를 확인했습니다."
REFS = [
    dict(name="Facial asymmetry: a current review", author="Thiesen G, Gribel BF, Freitas MPM", journal="Dental Press Journal of Orthodontics", year="2015",
         url="https://pubmed.ncbi.nlm.nih.gov/26691977/",
         vancouver="Thiesen G, Gribel BF, Freitas MPM. Facial asymmetry: a current review. Dental Press J Orthod. 2015;20(6):110-25. doi:10.1590/2177-6709.20.6.110-125.sar. PMID: 26691977."),
    dict(name="Facial asymmetry: a narrative review of the most common neurological causes", author="Chojdak-Łukasiewicz J, Paradowski B", journal="Symmetry", year="2022",
         doi="10.3390/sym14040737",
         vancouver="Chojdak-Łukasiewicz J, Paradowski B. Facial asymmetry: a narrative review of the most common neurological causes. Symmetry. 2022;14(4):737. doi:10.3390/sym14040737."),
    dict(name="Are temporomandibular disorders associated with facial asymmetry? A systematic review and meta-analysis", author="Carvalho Marques FB, de Lima LS, Emmerich Oliveira PL, et al.", journal="Orthodontics & Craniofacial Research", year="2020",
         doi="10.1111/ocr.12404",
         vancouver="Carvalho Marques FB, de Lima LS, Emmerich Oliveira PL, Magno MB, Ferreira DMTP, Regal de Castro AC, et al. Are temporomandibular disorders associated with facial asymmetry? A systematic review and meta-analysis. Orthod Craniofac Res. 2020. doi:10.1111/ocr.12404. PMID: 32608091."),
    dict(name="Correlations between mandibular asymmetries and temporomandibular disorders: a systematic review", author="Alqhtani N, Alshammery D, AlOtaibi N, et al.", journal="Journal of International Society of Preventive & Community Dentistry", year="2021",
         doi="10.4103/jispcd.JISPCD_130_21",
         vancouver="Alqhtani N, Alshammery D, AlOtaibi N, AlZamil F, Allaboon A, AlTuwaijri D, et al. Correlations between mandibular asymmetries and temporomandibular disorders: a systematic review. J Int Soc Prev Community Dent. 2021;11(5):481-9. doi:10.4103/jispcd.JISPCD_130_21. PMID: 34760791."),
    dict(name="Clinical practice guideline: Bell's palsy", author="Baugh RF, Basura GJ, Ishii LE, et al.", journal="Otolaryngology-Head and Neck Surgery", year="2013",
         url="https://pubmed.ncbi.nlm.nih.gov/24189771/",
         vancouver="Baugh RF, Basura GJ, Ishii LE, Schwartz SR, Drumheller CM, Burkholder R, et al. Clinical practice guideline: Bell's palsy. Otolaryngol Head Neck Surg. 2013;149(3 Suppl):S1-27. PMID: 24189771."),
    dict(name="Chuna (or Tuina) manual therapy for musculoskeletal disorders: a systematic review and meta-analysis of randomized controlled trials", author="Lee NW, Kim GH, Heo I, et al.", journal="Evidence-Based Complementary and Alternative Medicine", year="2017",
         doi="10.1155/2017/8218139",
         vancouver="Lee NW, Kim GH, Heo I, Kim KW, Ha IH, Lee JH, et al. Chuna (or Tuina) manual therapy for musculoskeletal disorders: a systematic review and meta-analysis of randomized controlled trials. Evid Based Complement Alternat Med. 2017;2017:8218139. doi:10.1155/2017/8218139. PMID: 29441114."),
]

LEAD = ("얼굴 좌우가 조금 다른 것은 대부분의 사람에게 있는 흔한 현상이며, 이전보다 눈에 띄게 달라졌거나 갑자기 생겼다면 원인을 확인해 볼 필요가 있습니다. "
        "뼈와 치아, 턱관절과 씹는 근육, 표정 근육과 신경, 목과 자세 중 어디에서 오는지에 따라 확인할 것과 진료 방법이 달라서, 갑자기 생긴 변화인지부터 가리는 것이 순서입니다.")


def build():
    src = open(bf.TEMPLATE, encoding="utf-8").read()
    he = src.index("</head>")
    head = src[:he]
    title = "안면비대칭 — 원인을 나누어 보는 방법과 진료 안내 | 부천 지인한의원"
    desc = "얼굴 좌우가 다른 이유를 뼈·치아, 턱관절, 표정 근육과 신경, 목과 자세로 나누어 보는 기준과 갑자기 생겼을 때 먼저 가야 하는 신호, 정안침·추나를 포함한 진료 방법을 부천 지인한의원이 근거 문헌과 함께 설명합니다."
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(title), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), head, count=1)
    head = head.replace("https://jeeinclinic.com/clinic/parking/", URL)
    head = head.replace("</style>", "  /* ASYM:START */" + bf.CSS + bc.EXTRA_CSS + "  /* ASYM:END */\n</style>", 1)
    faq_items = [(d["q"], bc.a_text(d["paras"], d.get("bullets", []), d.get("steps", [])) + (" " + " ".join(d["after"]) if d.get("after") else "")) for d in QA] + list(GENERAL)
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_items]}
    mwp = {"@context": "https://schema.org", "@type": "MedicalWebPage", "@id": URL + "#webpage", "url": URL,
           "name": "안면비대칭 — 원인을 나누어 보는 방법과 진료 안내", "inLanguage": "ko",
           "publisher": {"@id": SITE + "/#clinic"}, "isPartOf": {"@id": SITE + "/#website"},
           "about": {"@type": "MedicalCondition", "name": "안면비대칭", "alternateName": ["facial asymmetry"]},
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
  <div class="eyebrow">안면부질환 · 안면비대칭</div>
  <h1>거울 속 얼굴 좌우가 다른 모습이<br><em style="font-style:normal;color:var(--seal)">신경 쓰이셨나요?</em></h1>
  <p class="lead concl">%s</p>
  <figure class="fig" style="margin:0 0 18px"><img src="/images/asymmetry-illustration.webp" alt="부천한의원 안면비대칭" width="1200" height="800" loading="lazy" style="width:100%%;height:auto;border-radius:14px;display:block"><figcaption style="font-size:12.5px;color:var(--ink-soft);margin-top:6px;text-align:center">※ 이해를 돕기 위한 일러스트입니다.</figcaption></figure>
  <h2 class="h2b" style="margin-top:26px">진료의 기본 원칙</h2>
  <div class="pledge">%s</div>
  <h2 class="h2b" style="margin-top:30px">안면비대칭 Q&amp;A</h2>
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
  <div class="sib"><a href="/face/cheekbone-pain/">광대통증</a><a href="/face/periorbital-pain/">눈주위통증</a><a href="/face/asymmetry/" aria-current="page">안면비대칭</a><a href="/facial-palsy/">구안와사</a><a href="/trigeminal-neuralgia/">삼차신경통</a></div>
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
