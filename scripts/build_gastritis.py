# -*- coding: utf-8 -*-
"""위염(/digestion/gastritis/) 페이지 생성. 실행: cd scripts && python3 build_gastritis.py && python3 apply_nav.py
질환 소개글 기준: 결론 먼저·Q&A·환자용 요약·개인차 고지·Vancouver 참고문헌. 치료 방법: 한약·침·전자뜸·약침(봉침 제외).
(의료법 제56조 제2항 현행 확인은 law.go.kr 에서 별도 필요)"""
import json, os, re
import build_fees as bf
import build_column as bc
esc = bf.esc
SITE = "https://jeeinclinic.com"
URL = SITE + "/digestion/gastritis/"
OUT = os.path.join(bf.ROOT, "digestion", "gastritis", "index.html")

S_KYOTO = ("Sugano K 외. 헬리코박터 파일로리 위염에 대한 교토 국제 합의. Gut 2015", "https://doi.org/10.1136/gutjnl-2015-309252")
S_JUNG = ("Jung HK 외. 한국 헬리코박터 파일로리 감염 치료 임상진료지침 2020. Gut Liver 2021", "https://doi.org/10.5009/gnl20288")
S_JOO = ("Joo YE 외. 위축성 위염·장상피화생 유병률과 위험 요인(국내 전국 다기관). Gut Liver 2013", "https://doi.org/10.5009/gnl.2013.7.3.303")
S_MUN = ("Mun E 외. 장시간 근로와 내시경 위염의 단면 연구. BMJ Open 2021", "https://doi.org/10.1136/bmjopen-2021-050037")
S_CAO = ("Cao Y 외. 만성 위축성 위염에 대한 반하사심탕 메타분석. PLoS One 2020", "https://doi.org/10.1371/journal.pone.0241202")
S_KIM = ("Kim YS 외. 만성 위염에 대한 이중탕의 효과 메타분석. 대한한방내과학회지 2023", "https://doi.org/10.22246/jikm.2023.44.4.675")
S_MOAY = ("Moayyedi PM 외. ACG·CAG 소화불량 진료지침. Am J Gastroenterol 2017", "https://pubmed.ncbi.nlm.nih.gov/28631728/")
S_GOLD = ("Goldstein JL, Cryer B. NSAID 관련 위장관 손상의 위험 요인과 예방. Drug Healthc Patient Saf 2015", "https://doi.org/10.2147/DHPS.S71976")
S_OH = ("Oh JH 외. 한국 기능성 소화불량 임상 진료지침. J Neurogastroenterol Motil 2020", "https://doi.org/10.5056/jnm19209")

PLEDGE = [
    ("병원 검사가 먼저인 경우를 알려 드립니다", "체중이 이유 없이 줄거나, 변에 피가 섞이거나 검게 나오거나, 삼키기 어렵거나, 구토가 계속되면 한의원보다 소화기내과 진료와 검사를 먼저 권해 드립니다."),
    ("위염 진단은 내시경 결과를 기준으로 봅니다", "위염 여부는 증상만으로 알 수 없어, 받으신 위내시경·헬리코박터 검사 결과를 확인한 뒤 진료합니다."),
    ("치료 방법은 설명 후 정합니다", "한약·침·전자뜸·약침 중 필요한 방법을 진찰 후 설명드리고, 동의하신 뒤에 진행합니다."),
]

QA = [
    dict(q="위염은 어떤 병이고 왜 생기나요?",
         paras=["위염은 위 점막에 염증이 생긴 상태이며, 전 세계적으로 만성 위염의 대표적인 원인은 헬리코박터 파일로리균 감염입니다.",
                "교토 국제 합의는 위염을 원인에 따라 헬리코박터 감염, 약물, 자가면역, 알코올, 방사선, 화학 물질 등으로 나누어 보자고 정리했습니다."],
         bullets=["국내 8개 병원에서 위내시경을 받은 4,023명(2011년)을 조사한 연구에서 내시경 소견상 위축성 위염은 40.7%, 장상피화생은 12.5%였고, 헬리코박터 항체 양성은 59.8%였습니다. 조직검사 없이 내시경 소견만으로 판정한 수치라는 점이 저자들이 밝힌 한계입니다.",
                  "같은 연구에서 위축성 위염은 나이가 많을수록(60세 초과 교차비 5.00, 95% 신뢰구간 3.71–6.74), 남성(1.38), 헬리코박터 항체 양성(1.41)일수록 흔했습니다. 한국 성인의 헬리코박터 감염률은 54%(95% 신뢰구간 50.1–57.8%)로 추정된다고 국내 지침이 정리했습니다.",
                  "진통소염제(NSAID)는 위장관 손상 위험을 높입니다. 사용하지 않는 사람과 비교해 상부 위장관 출혈·천공의 상대 위험이 최대 4.7배로 보고되었고, 60세 초과, 이전 위장관 손상, 항응고제·스테로이드 병용이 위험 요인으로 꼽힙니다.",
                  "국내 건강검진 수검자 168,391명을 분석한 연구에서 주 55시간을 넘게 일하는 사람은 35~40시간 일하는 사람보다 미란성 위염의 유병 비가 1.025배(95% 신뢰구간 1.011–1.040)였고, 그 차이는 작았습니다. 근무시간을 스스로 보고한 단면 연구라 원인과 결과를 확정할 수 없고, 41~48시간 근무군은 오히려 기준군보다 유병 비가 낮았습니다."],
         srcs=[S_KYOTO, S_JOO, S_GOLD, S_MUN]),
    dict(q="위염이 있으면 어떤 증상이 나타나고, 어떻게 진단하나요?",
         paras=["위염은 증상이 없을 수도 있고, 있으면 식후 더부룩함이나 명치 통증 같은 소화불량 증상으로 나타나는 경우가 있습니다.",
                "진단은 내시경과 조직검사로 합니다. 교토 합의는 정확한 조직 평가를 위해 위의 전정부와 체부 양쪽에서 조직검사를 하자고 했고(합의율 92.1%), 위축과 장상피화생은 훈련된 의사가 영상 강화 내시경으로 볼 수 있으나 일반 내시경만으로는 부족해 조직검사가 필요하다고 했습니다."],
         bullets=["헬리코박터 위염은 증상이 없어도 감염성 질환으로 정의해야 한다는 데 합의했습니다(합의율 100%).",
                  "헬리코박터 위염은 일부 환자에서 소화불량의 원인이 되며, 제균 뒤에도 증상이 계속되면 기능성 소화불량으로 보자고 정리했습니다."],
         after=["내시경에서 위염 외 뚜렷한 이상이 없는데 소화불량이 계속되는 경우는 기능성 소화불량일 수 있습니다. 이 경우는 별도 칼럼에서 한국한의학연구원 임상시험을 정리했습니다."],
         links=[("소화불량 한약 임상시험 칼럼", "/columns/functional-dyspepsia-herbal/")],
         srcs=[S_KYOTO]),
    dict(q="병원 검사를 먼저 받아야 하는 경우는 언제인가요?",
         paras=["이유 없는 체중 감소, 혈변이나 검은 변, 삼킴 곤란, 계속되는 구토가 있거나 60세 이상에서 소화불량이 시작된 경우는 내시경 검사를 먼저 받는 것이 좋습니다."],
         bullets=["이유 없는 체중 감소",
                  "대변에 피가 섞이거나 검게 나옴",
                  "음식을 삼키기 어렵거나 삼킬 때 걸림",
                  "구토가 계속됨",
                  "60세 이상에서 소화불량이 새로 시작됨"],
         after=["미국·캐나다 소화기학회 공동 지침은 소화불량이 있는 60세 이상은 상부 위장관 내시경을 권고했습니다(조건부 권고). 위암 위험이 높은 지역에서 자랐거나 가족력이 있으면 더 어린 나이에도 내시경을 고려할 수 있다고 했습니다."],
         srcs=[S_MOAY]),
    dict(q="헬리코박터 검사와 제균 치료는 누가 받나요?",
         paras=["헬리코박터균에 감염된 위염은 제균 치료 대상이 되며, 지침마다 대상과 권고 강도를 다르게 두고 있어 내과 진료에서 상담을 받는 것이 좋습니다."],
         tables=[("지침별 제균 치료 관련 평가", ["지침", "내용"], [
             ["교토 국제 합의 2015", "감염된 사람에게는 다른 고려 사항이 없으면 제균 치료를 권함(합의율 100%). 위축이 오기 전에 제균하면 이득이 최대로 나타나고, 제균은 위암 위험을 낮추며 낮아지는 정도는 시행 시점의 위축 정도에 따라 달라짐"],
             ["한국 임상진료지침 2020", "기능성 소화불량: 장기적 증상 개선을 위한 제균을 권고(약한 권고, 근거 수준 높음). 위축성 위염·장상피화생: 제균 적응증에 대해 전문가 합의에 이르지 못했고 추가 연구가 필요하다고 정리"]])],
         bullets=["교토 합의는 제균 후 소화불량 증상이 좋아지는 데 최소 6개월이 걸릴 수 있고, 증상 개선에 필요한 치료 대상 수(NNT)가 코크란 분석에서 14, 더 최근 연구에서 8이었다고 정리했습니다.",
                  "제균이 위축·장상피화생을 되돌린다고 하지는 않았고, 진행을 멈추거나 위험을 줄이는 쪽으로 정리했습니다. 제균 후에도 위암 위험이 완전히 사라지지 않아(합의율 97.3%) 위험이 높은 사람은 추적 관찰이 필요하다고 했습니다."],
         srcs=[S_KYOTO, S_JUNG]),
    dict(q="병원에서는 위염을 어떻게 치료하나요?",
         paras=["병원에서는 원인에 따라 치료하며, 헬리코박터 감염이면 제균 치료를, 진통소염제가 원인이면 약 조정과 위 보호 치료를 합니다.",
                "국내 지침은 제균 치료 1차 요법으로 14일 표준 3제 요법, 10일 순차 요법, 10일 동시 요법을 권고했고(강한 권고), 항생제 내성으로 제균율이 낮아지는 점을 짚었습니다."],
         bullets=["지침이 정리한 제균율(치료 의도 분석)은 표준 3제 요법 전체 71.6%, 순차 요법 84.1%, 10일 동시 요법 85%였습니다.",
                  "표준 3제·순차·동시 요법이 실패하면 비스무트 4제 요법을 권고합니다. 다만 사람마다 쓸 수 있는 항생제가 달라 처방한 의사와 상의해야 합니다.",
                  "진통소염제를 오래 써야 하는 환자에게는 위산 억제제(PPI)를 함께 쓰는 방법이 문헌에 정리되어 있습니다. 구체적인 약과 용량은 처방한 의사와 상의해야 합니다."],
         after=["기능성 소화불량 진료지침은 위산 분비 억제제(강한 권고, 근거 수준 높음)와 위장관 운동 촉진제(강한 권고, 근거 수준 중등도)를 증상 치료로 제시합니다."],
         srcs=[S_JUNG, S_GOLD, S_OH]),
    dict(q="한약 같은 한방 치료는 위염에서 어떤 연구가 있나요?",
         paras=["만성 위염에 한약을 쓴 무작위시험을 모은 메타분석이 있으나, 대부분 중국에서 시행된 소규모 시험이고 연구 방법의 질에 한계가 있습니다."],
         tables=[("만성 위염 한약 체계적 문헌고찰", ["자료", "내용", "해석할 점"], [
             ["Cao 2020 (반하사심탕, 만성 위축성 위염, 무작위시험 26편 1,985명)", "임상 유효율은 23편을 합쳐 분석했고 반하사심탕 군에서 높았습니다(위험비 1.29, 95% 신뢰구간 1.24–1.35). 대조군은 위복춘, 위산 억제제, 헬리코박터 제균 요법, 도페리돈 등 시험마다 달랐습니다. 이상반응은 26편 중 15편만 보고했습니다.", "‘유효율’의 정의가 제시되지 않았고, 눈가림을 한 시험은 1편, 치료 기간은 모두 6개월 미만이었으며, 출판 편향이 의심되는 비대칭이 있었습니다. 증상 지표 일부는 이질성이 매우 컸습니다(I² 90% 이상)."],
             ["Kim 2023 (이중탕, 만성 위염, 중국 무작위시험 11편 959명)", "이중탕 가감방 단독 대 양약 4편의 총 유효율 위험비가 1.20(95% 신뢰구간 1.11–1.30), 양약과 병용 대 양약 7편이 1.21(1.14–1.28)이었습니다. 이상반응은 7편이 보고했고 군 간 차이가 없었으며 증상은 가벼웠습니다.", "위험 편향 평가에서 대부분 항목이 ‘불명확’이었고, 진단·평가 기준이 통일되지 않았으며, 출판 편향은 평가하지 않았습니다. 저자들도 연구 수와 질이 부족하다고 밝혔습니다."]])],
         srcs=[S_CAO, S_KIM]),
    dict(q="지인한의원에서는 어떻게 진료하나요?",
         paras=["지인한의원은 증상의 양상과 시기, 식사 습관, 복용 중인 약, 받은 위내시경·헬리코박터 검사 결과를 여쭙고 배를 진찰한 뒤 병원 검사가 먼저 필요한지부터 판단합니다.",
                "경고 증상이 있거나 60세 이상에서 소화불량이 새로 생겼다면 소화기내과 진료를 먼저 권해 드립니다. 한의 진료가 적합하다고 판단되면 한약, 침, 전자뜸, 약침 중 환자분의 상태에 맞는 방법을 골라 설명드리며, 이 치료를 모두 한꺼번에 하는 것은 아닙니다.",
                "한의 치료는 배의 불편이라고 해서 배만 다루지 않고 위와 연결된 경락선상의 경혈에도 함께 사용합니다."],
         tables=[("지인한의원의 치료 방법", ["치료", "어떤 치료인가요", "진료 때 확인하는 것"], [
             ["한약", "진찰 결과에 따라 처방을 정하고 한의원 안에서 직접 달여 드리는 치료", "복용 중인 약과 영양제, 약재 알레르기 여부, 위내시경 결과"],
             ["침", "가는 침으로 배와 팔다리의 경혈을 자극하는 치료. 위와 연결된 경락선상의 경혈도 함께 선택", "복부 피부 상태, 멍이 잘 드는지, 복용 중인 약"],
             ["전자뜸", "전기 열로 경혈 부위에 따뜻한 자극을 주는 치료. 연기가 나지 않는 방식이며, 침과 같이 경락선상의 경혈에 사용", "열감에 대한 반응, 피부 상태, 사용할 경혈의 위치"],
             ["약침", "한약재 추출 성분을 경혈에 주입하는 치료", "약재 알레르기 여부, 복용 중인 약"]])],
         after=["치료 반응과 경과는 사람마다 다르며 효과를 미리 단정할 수 없고, 어떤 치료도 설명을 듣고 동의하신 뒤에 진행합니다."],
         links=[("원내 탕전 칼럼", "/columns/herbal-decoction-inhouse/"), ("약침 안내", "/treatments/"), ("소화장애 안내", "/digestion/")],
         srcs=[]),
    dict(q="진료받을 때 무엇을 준비하면 좋은가요?",
         paras=["위내시경과 헬리코박터 검사를 받으셨다면 결과지를 가져오시고, 증상이 나타나는 시간과 먹은 음식, 복용 중인 약을 함께 정리해 오시면 진료에 도움이 됩니다."],
         bullets=["검사 결과: 위내시경, 조직검사, 헬리코박터 검사(호기·대변·혈액) 결과가 있으면 가져와 주세요.",
                  "증상 기록: 속쓰림·더부룩함·통증이 생기는 시간과 식사와의 관계를 1~2주 적어 보세요.",
                  "복용 중인 약: 진통소염제, 아스피린, 스테로이드, 항응고제, 영양제를 모두 알려 주세요.",
                  "음주와 흡연, 커피 등 평소 습관도 알려 주세요."],
         after=["증상 기록은 하루 이틀만으로는 패턴을 알기 어려우니 가능하면 1~2주 이상 적어 오시는 것이 좋습니다."],
         srcs=[]),
]

GENERAL = [
    ("진료 예약은 어떻게 하나요?",
     "전화, 카카오톡 문의, 네이버 예약으로 가능합니다. 진료시간은 평일 9시 30분~20시 30분, 토요일 9시~15시입니다."),
]

SUMMARY5 = [
    "위염은 위 점막에 염증이 생긴 상태이고, 만성 위염의 대표적인 원인은 헬리코박터균 감염입니다.",
    "위염은 증상만으로 알 수 없어 위내시경과 조직검사로 확인합니다.",
    "체중 감소, 혈변이나 검은 변, 삼킴 곤란, 계속되는 구토가 있거나 60세 이상이면 내시경 검사를 먼저 받으세요.",
    "헬리코박터 제균 치료의 대상과 권고 강도는 지침마다 달라 내과 진료에서 상담이 필요합니다.",
    "지인한의원은 병원 검사 필요 여부를 먼저 살핀 뒤 한약·침·전자뜸·약침 중 필요한 방법을 설명드리고 동의하신 뒤에 진행합니다.",
]
INDIV = "위염의 원인과 내시경 소견, 헬리코박터 검사 여부, 복용 중인 약에 따라 확인할 것과 진료 방향이 달라질 수 있어 진찰 후 정합니다."
REFS_NOTE = "서식은 Vancouver(저자. 제목. 학술지. 연도;권(호):쪽. DOI. PMID)로 통일했습니다. 6편 중 3편이 2021년 이후 문헌이며, 한약 연구는 대부분 중국에서 시행된 소규모 시험을 모은 메타분석입니다."
REFS = [
    dict(name="Kyoto global consensus report on Helicobacter pylori gastritis", author="Sugano K, et al.", journal="Gut", year="2015",
         doi="10.1136/gutjnl-2015-309252",
         vancouver="Sugano K, Tack J, Kuipers EJ, Graham DY, El-Omar EM, Miura S, et al. Kyoto global consensus report on Helicobacter pylori gastritis. Gut. 2015;64(9):1353-1367. doi:10.1136/gutjnl-2015-309252. PMCID: PMC4552923."),
    dict(name="Evidence-based guidelines for the treatment of Helicobacter pylori infection in Korea 2020", author="Jung HK, et al.", journal="Gut and Liver", year="2021",
         doi="10.5009/gnl20288",
         vancouver="Jung HK, Kang SJ, Lee YC, Yang HJ, Park SY, Shin CM, et al. Evidence-based guidelines for the treatment of Helicobacter pylori infection in Korea 2020. Gut Liver. 2021;15(2):168-195. doi:10.5009/gnl20288. PMID: 33468712."),
    dict(name="Prevalence and risk factors of atrophic gastritis and intestinal metaplasia: a nationwide multicenter prospective study in Korea", author="Joo YE, et al.", journal="Gut and Liver", year="2013",
         doi="10.5009/gnl.2013.7.3.303",
         vancouver="Joo YE, Park HK, Myung DS, Baik GH, Shin JE, Seo GS, et al. Prevalence and risk factors of atrophic gastritis and intestinal metaplasia: a nationwide multicenter prospective study in Korea. Gut Liver. 2013;7(3):303-310. doi:10.5009/gnl.2013.7.3.303. PMID: 23710311."),
    dict(name="Cross-sectional association between long working hours and endoscopic gastritis: the Kangbuk Samsung Health Study", author="Mun E, et al.", journal="BMJ Open", year="2021",
         doi="10.1136/bmjopen-2021-050037",
         vancouver="Mun E, Lee Y, Lee W, Park S. Cross-sectional association between long working hours and endoscopic gastritis: the Kangbuk Samsung Health Study. BMJ Open. 2021;11(9):e050037. doi:10.1136/bmjopen-2021-050037. PMID: 34479937."),
    dict(name="Efficacy of Banxia Xiexin decoction for chronic atrophic gastritis: a systematic review and meta-analysis", author="Cao Y, et al.", journal="PLoS One", year="2020",
         doi="10.1371/journal.pone.0241202",
         vancouver="Cao Y, Zheng Y, Niu J, Zhu C, Yang D, Rong F, et al. Efficacy of Banxia Xiexin decoction for chronic atrophic gastritis: a systematic review and meta-analysis. PLoS One. 2020;15(10):e0241202. doi:10.1371/journal.pone.0241202. PMID: 33108375."),
    dict(name="만성 위염에 대한 이중탕(理中湯)의 효과: 체계적 문헌 고찰 및 메타 분석", author="Kim YS, et al.", journal="대한한방내과학회지", year="2023",
         doi="10.22246/jikm.2023.44.4.675",
         vancouver="Kim YS, Lee YS, Kim KM, Jin MH. 만성 위염에 대한 이중탕(理中湯)의 효과: 체계적 문헌 고찰 및 메타 분석. 대한한방내과학회지. 2023;44(4):675-702. doi:10.22246/jikm.2023.44.4.675."),
]

LEAD = ("위염은 위 점막에 염증이 생긴 상태이고 만성 위염의 대표적인 원인은 헬리코박터균 감염이며, 증상만으로는 알 수 없어 내시경 결과를 기준으로 봅니다. "
        "체중 감소·혈변·삼킴 곤란·구토가 있거나 60세 이상이면 병원 검사가 먼저이고, 지인한의원은 이를 살핀 뒤 한약·침·전자뜸·약침 중 필요한 방법을 설명드립니다.")


def build():
    src = open(bf.TEMPLATE, encoding="utf-8").read()
    he = src.index("</head>")
    head = src[:he]
    title = "위염 — 원인과 헬리코박터, 병원 검사 기준, 한약 연구, 진료 안내 | 부천 지인한의원"
    desc = "위염의 원인(헬리코박터·진통소염제 등)과 진단, 병원 검사가 먼저인 경우, 헬리코박터 제균 지침, 만성 위염 한약 연구와 지인한의원의 한약·침·전자뜸·약침 진료 방법을 근거 문헌과 함께 설명합니다."
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(title), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), head, count=1)
    head = head.replace("https://jeeinclinic.com/clinic/parking/", URL)
    head = head.replace("</style>", "  /* GASTRITIS:START */" + bf.CSS + bc.EXTRA_CSS + "  /* GASTRITIS:END */\n</style>", 1)
    faq_items = [(d["q"], bc.a_text(d["paras"], d.get("bullets", []), d.get("steps", [])) + (" " + " ".join(d["after"]) if d.get("after") else "")) for d in QA] + list(GENERAL)
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_items]}
    mwp = {"@context": "https://schema.org", "@type": "MedicalWebPage", "@id": URL + "#webpage", "url": URL,
           "name": "위염 — 원인과 헬리코박터, 병원 검사 기준, 한약 연구, 진료 안내", "inLanguage": "ko",
           "publisher": {"@id": SITE + "/#clinic"}, "isPartOf": {"@id": SITE + "/#website"},
           "about": {"@type": "MedicalCondition", "name": "위염", "alternateName": ["gastritis", "만성 위염", "위축성 위염", "미란성 위염", "헬리코박터 위염"]},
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
  <div class="eyebrow">내과 · 소화장애 · 위염</div>
  <h1>속이 쓰리고 더부룩한 일이<br><em style="font-style:normal;color:var(--seal)">자꾸 반복되시나요?</em></h1>
  <p class="lead concl">%s</p>
  <figure class="fig" style="margin:0 0 18px"><img src="/images/gastritis-illustration.webp" alt="부천한의원 위염" width="1200" height="675" loading="lazy" style="width:100%%;height:auto;border-radius:14px;display:block"><figcaption style="font-size:12.5px;color:var(--ink-soft);margin-top:6px;text-align:center">※ 이해를 돕기 위한 일러스트입니다.</figcaption></figure>
  <h2 class="h2b" style="margin-top:26px">진료의 기본 원칙</h2>
  <div class="pledge">%s</div>
  <h2 class="h2b" style="margin-top:30px">위염 Q&amp;A</h2>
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
  <h2>소화장애 관련 다른 안내</h2>
  <div class="sib"><a href="/digestion/gastric-spasm/">위경련</a><a href="/digestion/gastric-ulcer/">위궤양</a><a href="/digestion/gastritis/" aria-current="page">위염</a><a href="/digestion/ibs/">과민성대장증후군</a><a href="/digestion/">소화장애</a></div>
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
