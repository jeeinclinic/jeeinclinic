# -*- coding: utf-8 -*-
"""위궤양(/digestion/gastric-ulcer/) 페이지 생성. 실행: cd scripts && python3 build_ulcer.py && python3 apply_nav.py
질환 소개글 기준: 결론 먼저·Q&A·환자용 요약·개인차 고지·Vancouver 참고문헌. 치료 방법: 한약·침·전자뜸·약침(봉침 제외).
(의료법 제56조 제2항 현행 확인은 law.go.kr 에서 별도 필요)"""
import json, os, re
import build_fees as bf
import build_column as bc
esc = bf.esc
SITE = "https://jeeinclinic.com"
URL = SITE + "/digestion/gastric-ulcer/"
OUT = os.path.join(bf.ROOT, "digestion", "gastric-ulcer", "index.html")

S_JAMA = ("Vakil N. 소화성 궤양 질환 리뷰. JAMA 2024", "https://doi.org/10.1001/jama.2024.19094")
S_BMJ = ("Sverdén E 외. 소화성 궤양 질환 임상 업데이트. BMJ 2019", "https://doi.org/10.1136/bmj.l5495")
S_SEL = ("Selinger CP 외. 위궤양의 악성 비율과 추적 내시경 위험도 분류. Endosc Int Open 2016", "https://doi.org/10.1055/s-0042-106959")
S_JOO = ("Joo MK 외. 약제 연관 소화성궤양 임상 진료지침 개정안 2020. Korean J Gastroenterol 2020", "https://doi.org/10.4166/kjg.2020.76.3.108")
S_JUNG = ("Jung HK 외. 한국 헬리코박터 파일로리 감염 치료 임상진료지침 2020. Gut Liver 2021", "https://doi.org/10.5009/gnl20288")
S_KIMG = ("Kim M 외. 헬리코박터 연관 위궤양의 감초사심탕 임상 연구 동향. 대한한방내과학회지 2024", "https://doi.org/10.22246/jikm.2024.45.4.533")
S_LEE = ("Lee YR 외. 소화성 궤양에 대한 오패산 메타분석. 대한한방내과학회지 2018", "https://doi.org/10.22246/jikm.2018.39.6.1136")
S_MOAY = ("Moayyedi PM 외. ACG·CAG 소화불량 진료지침. Am J Gastroenterol 2017", "https://pubmed.ncbi.nlm.nih.gov/28631728/")

PLEDGE = [
    ("병원 검사가 먼저인 경우를 알려 드립니다", "검은 변이나 피가 섞인 변, 피를 토함, 갑작스럽고 심한 복통, 계속되는 구토가 있으면 한의원보다 응급실·소화기내과 진료를 먼저 권해 드립니다."),
    ("궤양 진단은 내시경 결과를 기준으로 봅니다", "위궤양 여부와 악성 여부는 증상으로 알 수 없어, 받으신 위내시경·조직검사·헬리코박터 검사 결과를 확인한 뒤 진료합니다."),
    ("치료 방법은 설명 후 정합니다", "한약·침·전자뜸·약침 중 필요한 방법을 진찰 후 설명드리고, 동의하신 뒤에 진행합니다."),
]

QA = [
    dict(q="위궤양은 어떤 병이고 왜 생기나요?",
         paras=["위궤양은 위 점막이 깊이까지 패인 상태이며, 주된 원인은 헬리코박터 파일로리균 감염과 아스피린·진통소염제(NSAID) 복용입니다.",
                "임상 업데이트는 소화성 궤양을 위나 십이지장에서 깊이가 보이는 3~5mm 이상의 점막 결손으로 정의했습니다."],
         bullets=["미국 리뷰에 따르면 소화성 궤양 환자의 약 42%에서 헬리코박터 감염이, 약 36%에서 아스피린 또는 NSAID 사용이 원인으로 확인되었습니다.",
                  "국내 지침이 인용한 국내 연구에서는 1995년부터 2005년 사이 헬리코박터 감염은 줄었지만 소화성 궤양과 위궤양 유병률은 늘었고, 저자들은 NSAID·아스피린 사용 증가와 연관지었습니다.",
                  "궤양 출혈의 상대 위험은 이전에 궤양 합병증이 있었던 경우 13.5배(95% 신뢰구간 10.3–17.7), NSAID를 여러 개 쓰면 9.0배, 항응고제를 함께 쓰면 6.4배로 보고되었습니다. 나이가 많을수록(25~49세 대비 50대 1.6배, 60대 3.1배, 70대 5.6배) 높았습니다."],
         srcs=[S_JAMA, S_BMJ, S_JOO]),
    dict(q="위궤양이 있으면 어떤 증상이 나타나고, 어떻게 진단하나요?",
         paras=["위궤양은 윗배 통증이나 속쓰림 같은 소화불량 증상으로 나타나는 경우가 있고, 증상만으로는 위염이나 기능성 소화불량과 구별할 수 없습니다.",
                "진단은 위내시경으로 하며, 미국 리뷰는 내시경이 소화성 궤양을 확정 진단한다고 했습니다."],
         bullets=["미국 리뷰에 따르면 일차 진료에서 윗배 통증으로 온 환자의 약 10%가 궤양이 원인이었습니다.",
                  "임상 업데이트는 헬리코박터 검사를 소화성 궤양이 의심되는 환자에 시행하라고 했습니다. 합병증이 없는 60세 미만은 검사 후 양성이면 치료하는 방식이 적절하다고 정리했습니다."],
         after=["내시경에서 궤양이 없는데 소화불량이 계속되는 경우는 기능성 소화불량일 수 있습니다. 이는 별도 칼럼에서 정리했습니다."],
         links=[("소화불량 한약 임상시험 칼럼", "/columns/functional-dyspepsia-herbal/"), ("위염 안내", "/digestion/gastritis/")],
         srcs=[S_JAMA, S_BMJ]),
    dict(q="병원 검사나 응급 진료를 먼저 받아야 하는 경우는 언제인가요?",
         paras=["검은 변이나 피가 섞인 변, 피를 토함, 갑작스럽고 심한 복통, 계속되는 구토가 있으면 궤양 합병증일 수 있어 응급실이나 소화기내과 진료를 먼저 받아야 합니다."],
         bullets=["검은 변이나 피가 섞인 변, 피를 토함(출혈이 의심되는 경우)",
                  "갑자기 시작된 심한 복통(천공이 의심되는 경우)",
                  "음식을 삼키기 어렵거나 구토가 계속됨",
                  "이유 없는 체중 감소",
                  "60세 이상에서 소화불량이 새로 시작됨"],
         after=["임상 업데이트는 출혈, 천공 같은 합병증이 있는 환자를 응급실로 신속히 보내라고 정리했습니다. 미국 리뷰는 궤양 합병증으로 출혈, 천공, 유문부 폐색을 들었습니다. 미국·캐나다 소화기학회 공동 지침은 소화불량이 있는 60세 이상에게 상부 위장관 내시경을 권고했습니다(조건부 권고)."],
         srcs=[S_BMJ, S_JAMA, S_MOAY]),
    dict(q="위궤양은 암과 구별하기 위해 조직검사와 추적 검사를 하나요?",
         paras=["위궤양은 간혹 위암이나 림프종이 궤양 모양으로 나타나므로, 내시경 때 궤양 부위에서 조직검사를 하고 낫는지 추적하는 방법이 논의됩니다."],
         bullets=["영국 한 병원의 432명 연구에서 위궤양으로 진단된 환자의 6%(27명)에서 악성 병변이 확인되었고, 이 중 93%는 첫 내시경의 조직검사에서 발견되었습니다.",
                  "첫 조직검사가 양성이고 내시경 모양도 양성이었던 환자에서 추적 내시경으로 새로 발견된 암은 0.9%(225명 중 2명)였습니다."],
         after=["이 연구의 저자들은 모든 위궤양에 조직검사를 하자고 했고, 추적 내시경은 모든 환자에게 필요하지 않을 수 있다고 했습니다. 지침별로 의견이 달라 영국 NICE는 모든 위궤양에 8주 후 추적 내시경을 권하고, 미국 소화기내시경학회는 선택된 경우에만 권한다고 소개되었습니다. 후향 연구라는 한계가 있으므로 추적 여부는 담당 의사와 상의해야 합니다."],
         srcs=[S_SEL]),
    dict(q="헬리코박터 검사와 제균 치료는 위궤양에서 어떤 의미가 있나요?",
         paras=["헬리코박터균이 확인된 위궤양은 제균 치료가 재발을 줄이는 핵심 치료이며, 국내 제균 지침도 소화성 궤양을 제균 치료 대상으로 분류합니다."],
         bullets=["미국 리뷰는 헬리코박터를 제균하면 소화성 궤양 재발률이 약 50~60%에서 0~2%로 낮아진다고 정리했습니다.",
                  "국내 지침은 제균 1차 요법으로 14일 표준 3제 요법, 10일 순차 요법, 10일 동시 요법을 권고했고(강한 권고), 이들 요법이 실패하면 비스무트 4제 요법을 권고합니다.",
                  "국내 헬리코박터균의 클래리스로마이신 내성률은 2018년 전국 조사에서 17.8%였습니다. 내성 때문에 제균율이 낮아지는 점은 지침이 짚은 문제입니다."],
         after=["제균 치료 후에는 성공했는지 확인 검사가 필요하며, 검사 시기와 약 복용 중단 기간은 처방한 의사의 안내를 따라야 합니다."],
         srcs=[S_JAMA, S_JUNG]),
    dict(q="진통소염제나 아스피린이 원인인 궤양은 어떻게 하나요?",
         paras=["진통소염제(NSAID)가 원인이면 먼저 약을 끊거나 바꿀 수 있는지 처방 의사와 상의하고, 계속 써야 하면 위 보호 치료를 함께 합니다."],
         bullets=["미국 리뷰는 NSAID를 중단하면 내시경으로 확인된 궤양의 95%가 낫고 재발률이 40%에서 9%로 낮아진다고 정리했습니다.",
                  "국내 지침은 NSAID를 오래 써야 하는 위험군에게 저용량 위산 억제제(PPI)를 함께 쓰도록 권고했습니다(강한 권고, 근거 수준 높음).",
                  "같은 지침은 NSAID를 장기간 쓰기 전에 헬리코박터 검사와 제균을 권고했습니다(강한 권고, 근거 수준 높음). 다만 제균 시험을 모은 분석에서 궤양 예방 효과는 전체 위험비 0.54(95% 신뢰구간 0.31–0.94)였으나, 만성 NSAID 사용자만 보면 0.92(0.58–1.46)로 뚜렷하지 않았습니다.",
                  "심혈관 위험이 낮으면 선택적 COX-2 억제제를 고려할 수 있다고 권고했습니다(강한 권고, 근거 수준 높음)."],
         after=["아스피린이나 항응고제는 심혈관 질환 때문에 처방된 약일 수 있어, 임의로 끊지 말고 반드시 처방한 의사와 상의해야 합니다."],
         srcs=[S_JAMA, S_JOO]),
    dict(q="한약 같은 한방 치료는 위궤양에서 어떤 연구가 있나요?",
         paras=["위궤양이나 소화성 궤양에 한약을 쓴 임상시험을 정리한 연구가 있으나, 모두 중국에서 시행된 소규모 시험이고 연구 방법의 질에 한계가 있습니다."],
         tables=[("궤양 한약 연구 정리", ["자료", "내용", "해석할 점"], [
             ["Kim 2024 (감초사심탕, 헬리코박터 연관 위궤양, 무작위시험 8편 635명)", "모든 시험이 양약 4제 요법(PPI·비스무트·메트로니다졸·테트라사이클린)을 대조군으로 했고, 7편은 감초사심탕을 4제 요법에 더한 군이었습니다. 제균율은 7편에서 한약 추가 군이 유의하게 높았고, 재발률은 5편에서 한약 추가 군이 4.88~10.3%, 대조군이 24.39~66.7%였습니다.", "합쳐서 계산한 메타분석이 아니라 동향 고찰이며, 시험마다 ‘총 유효율’ 정의가 달랐고 내시경 궤양 치유율은 표준 지표로 제시되지 않았습니다. 눈가림이 없어 수행 편향 위험이 8편 모두 높았고, 이상반응은 3편만 보고했습니다."],
             ["Lee 2018 (오패산, 소화성 궤양, 무작위시험 12편)", "오패산을 3제 요법에 더한 군은 3제 요법만 한 군보다 총 유효율(위험비 1.26, 95% 신뢰구간 1.17–1.35), 제균율(1.23), 재발(0.31, 0.12–0.82)에서 유리했습니다. 위산 억제제와 직접 비교한 4편에서는 차이가 뚜렷하지 않았습니다(위험비 1.19, 0.95–1.50).", "대부분 연구가 편향 위험을 평가하기 어려울 정도로 방법을 자세히 기술하지 않았고, 저자들도 더 잘 설계된 연구가 필요하다고 밝혔습니다. 위궤양과 십이지장궤양을 구분하지 않은 분석입니다."]])],
         after=["두 연구 모두 한약이 ‘양약 치료를 대신한다’가 아니라 ‘양약 치료에 더했을 때’를 본 결과가 중심입니다."],
         srcs=[S_KIMG, S_LEE]),
    dict(q="지인한의원에서는 어떻게 진료하나요?",
         paras=["지인한의원은 증상의 양상과 시기, 식사 습관, 복용 중인 진통소염제·아스피린·항응고제, 받은 위내시경·조직검사·헬리코박터 검사 결과를 여쭙고 배를 진찰한 뒤 병원 검사가 먼저 필요한지부터 판단합니다.",
                "출혈이나 천공이 의심되는 증상이 있거나 궤양이 내시경으로 확인되었는데 아직 치료를 시작하지 않았다면 소화기내과 진료를 먼저 권해 드립니다. 한의 진료가 적합하다고 판단되면 한약, 침, 전자뜸, 약침 중 환자분의 상태에 맞는 방법을 골라 설명드리며, 이 치료를 모두 한꺼번에 하는 것은 아닙니다.",
                "한의 치료는 배의 불편이라고 해서 배만 다루지 않고 위와 연결된 경락선상의 경혈에도 함께 사용합니다."],
         tables=[("지인한의원의 치료 방법", ["치료", "어떤 치료인가요", "진료 때 확인하는 것"], [
             ["한약", "진찰 결과에 따라 처방을 정하고 한의원 안에서 직접 달여 드리는 치료", "복용 중인 약과 영양제, 약재 알레르기 여부, 위내시경·헬리코박터 검사 결과"],
             ["침", "가는 침으로 배와 팔다리의 경혈을 자극하는 치료. 위와 연결된 경락선상의 경혈도 함께 선택", "항응고제 복용 여부, 복부 피부 상태, 멍이 잘 드는지"],
             ["전자뜸", "전기 열로 경혈 부위에 따뜻한 자극을 주는 치료. 연기가 나지 않는 방식이며, 침과 같이 경락선상의 경혈에 사용", "열감에 대한 반응, 피부 상태, 사용할 경혈의 위치"],
             ["약침", "한약재 추출 성분을 경혈에 주입하는 치료", "약재 알레르기 여부, 복용 중인 약"]])],
         after=["치료 반응과 경과는 사람마다 다르며 효과를 미리 단정할 수 없고, 어떤 치료도 설명을 듣고 동의하신 뒤에 진행합니다."],
         links=[("원내 탕전 칼럼", "/columns/herbal-decoction-inhouse/"), ("약침 안내", "/treatments/"), ("소화장애 안내", "/digestion/")],
         srcs=[]),
    dict(q="진료받을 때 무엇을 준비하면 좋은가요?",
         paras=["위내시경·조직검사·헬리코박터 검사를 받으셨다면 결과지를 가져오시고, 증상이 나타나는 시간과 복용 중인 약, 평소 드시는 진통제를 함께 정리해 오시면 진료에 도움이 됩니다."],
         bullets=["검사 결과: 위내시경, 조직검사, 헬리코박터 검사(호기·대변·혈액) 결과와 제균 치료를 받은 적이 있는지 알려 주세요.",
                  "복용 중인 약: 진통소염제, 아스피린, 스테로이드, 항응고제, 항혈소판제, 위산 억제제, 영양제를 모두 알려 주세요.",
                  "증상 기록: 속쓰림·통증이 생기는 시간과 식사와의 관계를 1~2주 적어 보세요.",
                  "음주와 흡연 등 평소 습관도 알려 주세요."],
         after=["증상 기록은 하루 이틀만으로는 패턴을 알기 어려우니 가능하면 1~2주 이상 적어 오시는 것이 좋습니다."],
         srcs=[]),
]

GENERAL = [
    ("진료 예약은 어떻게 하나요?",
     "전화, 카카오톡 문의, 네이버 예약으로 가능합니다. 진료시간은 평일 9시 30분~20시 30분, 토요일 9시~15시입니다."),
]

SUMMARY5 = [
    "위궤양의 주된 원인은 헬리코박터균 감염과 아스피린·진통소염제 복용이며, 확진은 위내시경으로 합니다.",
    "검은 변이나 피가 섞인 변, 피를 토함, 갑작스러운 심한 복통, 계속되는 구토는 응급실이나 소화기내과 진료가 먼저입니다.",
    "위궤양은 암과 구별하기 위해 조직검사를 하며, 추적 내시경 여부는 지침마다 달라 담당 의사와 상의해야 합니다.",
    "헬리코박터가 확인되면 제균 치료가 재발을 줄이는 핵심이고, 진통소염제가 원인이면 약 조정과 위 보호 치료를 먼저 의논합니다.",
    "지인한의원은 병원 검사 필요 여부를 먼저 살핀 뒤 한약·침·전자뜸·약침 중 필요한 방법을 설명드리고 동의하신 뒤에 진행합니다.",
]
INDIV = "위궤양의 원인과 내시경 소견, 헬리코박터 검사 여부, 복용 중인 진통소염제·아스피린·항응고제에 따라 확인할 것과 진료 방향이 달라질 수 있어 진찰 후 정합니다."
REFS_NOTE = "서식은 Vancouver(저자. 제목. 학술지. 연도;권(호):쪽. DOI. PMID)로 통일했습니다. 7편 중 3편이 2021년 이후 문헌이며, 한약 연구는 중국에서 시행된 소규모 시험을 모은 정리 연구입니다."
REFS = [
    dict(name="Peptic ulcer disease: a review", author="Vakil N", journal="JAMA", year="2024", doi="10.1001/jama.2024.19094",
         vancouver="Vakil N. Peptic ulcer disease: a review. JAMA. 2024;332(21):1832-1842. doi:10.1001/jama.2024.19094. PMID: 39466269."),
    dict(name="Peptic ulcer disease", author="Sverdén E, et al.", journal="BMJ", year="2019", doi="10.1136/bmj.l5495",
         vancouver="Sverdén E, Agréus L, Dunn JM, Lagergren J. Peptic ulcer disease. BMJ. 2019;367:l5495. doi:10.1136/bmj.l5495."),
    dict(name="Gastric ulcers: malignancy yield and risk stratification for follow-up endoscopy", author="Selinger CP, et al.", journal="Endoscopy International Open", year="2016", doi="10.1055/s-0042-106959",
         vancouver="Selinger CP, Cochrane R, Thanaraj S, Sainsbury A, Subramanian V, Everett S. Gastric ulcers: malignancy yield and risk stratification for follow-up endoscopy. Endosc Int Open. 2016;4(6):E709-E714. doi:10.1055/s-0042-106959. PMID: 27556082."),
    dict(name="약제 연관 소화성궤양의 임상 진료지침 개정안 2020", author="Joo MK, et al.", journal="대한소화기학회지", year="2020", doi="10.4166/kjg.2020.76.3.108",
         vancouver="Joo MK, Park CH, Kim JS, Park JM, Ahn JY, Lee BE, et al. 약제 연관 소화성궤양의 임상 진료지침 개정안 2020. Korean J Gastroenterol. 2020;76(3):108-133. doi:10.4166/kjg.2020.76.3.108."),
    dict(name="Evidence-based guidelines for the treatment of Helicobacter pylori infection in Korea 2020", author="Jung HK, et al.", journal="Gut and Liver", year="2021", doi="10.5009/gnl20288",
         vancouver="Jung HK, Kang SJ, Lee YC, Yang HJ, Park SY, Shin CM, et al. Evidence-based guidelines for the treatment of Helicobacter pylori infection in Korea 2020. Gut Liver. 2021;15(2):168-195. doi:10.5009/gnl20288. PMID: 33468712."),
    dict(name="헬리코박터 파일로리 연관 위궤양의 감초사심탕 치료에 대한 임상 연구 동향 고찰", author="Kim M, et al.", journal="대한한방내과학회지", year="2024", doi="10.22246/jikm.2024.45.4.533",
         vancouver="Kim M, Park C, Park J, Ko S. 헬리코박터 파일로리 연관 위궤양의 감초사심탕(甘草瀉心湯) 치료에 대한 임상 연구 동향 고찰. 대한한방내과학회지. 2024;45(4):533-548. doi:10.22246/jikm.2024.45.4.533."),
    dict(name="소화성 궤양에 대한 오패산의 치료효과: 체계적 문헌고찰과 메타분석", author="Lee YR, et al.", journal="대한한방내과학회지", year="2018", doi="10.22246/jikm.2018.39.6.1136",
         vancouver="Lee Y, Cho N, Kim K, Choi H, Kim S. 소화성 궤양에 대한 오패산의 치료효과: 체계적 문헌고찰과 메타분석. 대한한방내과학회지. 2018;39(6):1136-1149. doi:10.22246/jikm.2018.39.6.1136."),
]

LEAD = ("위궤양은 위 점막이 깊이까지 패인 상태로, 주된 원인은 헬리코박터균 감염과 진통소염제·아스피린 복용이며 확진은 내시경으로 합니다. "
        "출혈·천공이 의심되는 증상이 있으면 병원 진료가 먼저이고, 지인한의원은 이를 살핀 뒤 한약·침·전자뜸·약침 중 필요한 방법을 설명드립니다.")


def build():
    src = open(bf.TEMPLATE, encoding="utf-8").read()
    he = src.index("</head>")
    head = src[:he]
    title = "위궤양 — 원인, 병원 검사·응급 기준, 헬리코박터 제균, 한약 연구, 진료 안내 | 부천 지인한의원"
    desc = "위궤양의 원인(헬리코박터·진통소염제)과 진단, 병원·응급 진료가 먼저인 경우, 조직검사와 추적 내시경, 헬리코박터 제균 지침, 궤양 한약 연구와 지인한의원의 한약·침·전자뜸·약침 진료 방법을 근거 문헌과 함께 설명합니다."
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(title), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), head, count=1)
    head = head.replace("https://jeeinclinic.com/clinic/parking/", URL)
    head = head.replace("</style>", "  /* ULCER:START */" + bf.CSS + bc.EXTRA_CSS + "  /* ULCER:END */\n</style>", 1)
    faq_items = [(d["q"], bc.a_text(d["paras"], d.get("bullets", []), d.get("steps", [])) + (" " + " ".join(d["after"]) if d.get("after") else "")) for d in QA] + list(GENERAL)
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_items]}
    mwp = {"@context": "https://schema.org", "@type": "MedicalWebPage", "@id": URL + "#webpage", "url": URL,
           "name": "위궤양 — 원인, 병원 검사·응급 기준, 헬리코박터 제균, 한약 연구, 진료 안내", "inLanguage": "ko",
           "publisher": {"@id": SITE + "/#clinic"}, "isPartOf": {"@id": SITE + "/#website"},
           "about": {"@type": "MedicalCondition", "name": "위궤양", "alternateName": ["gastric ulcer", "소화성 궤양", "peptic ulcer", "헬리코박터 위궤양"]},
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
  <div class="eyebrow">내과 · 소화장애 · 위궤양</div>
  <h1>명치가 쓰리고 아픈 일이<br><em style="font-style:normal;color:var(--seal)">자꾸 반복되시나요?</em></h1>
  <p class="lead concl">%s</p>
  <figure class="fig" style="margin:0 0 18px"><img src="/images/gastric-ulcer-illustration.webp" alt="부천한의원 위궤양" width="1200" height="675" loading="lazy" style="width:100%%;height:auto;border-radius:14px;display:block"><figcaption style="font-size:12.5px;color:var(--ink-soft);margin-top:6px;text-align:center">※ 이해를 돕기 위한 일러스트입니다.</figcaption></figure>
  <h2 class="h2b" style="margin-top:26px">진료의 기본 원칙</h2>
  <div class="pledge">%s</div>
  <h2 class="h2b" style="margin-top:30px">위궤양 Q&amp;A</h2>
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
  <div class="sib"><a href="/digestion/gastric-spasm/">위경련</a><a href="/digestion/gastric-ulcer/" aria-current="page">위궤양</a><a href="/digestion/gastritis/">위염</a><a href="/digestion/ibs/">과민성대장증후군</a><a href="/digestion/">소화장애</a></div>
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
