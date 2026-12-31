# -*- coding: utf-8 -*-
"""위경련(/digestion/gastric-spasm/) 페이지 생성. 실행: cd scripts && python3 build_cramp.py && python3 apply_nav.py
질환 소개글 기준: 결론 먼저·Q&A·환자용 요약·개인차 고지·Vancouver 참고문헌. 치료 방법: 한약·침·전자뜸·약침(봉침 제외).
'위경련'은 정의된 진단명이 아니라 명치 통증을 가리키는 일상어이므로, 감별 질환과 병원 우선 기준을 앞에 둔다.
(의료법 제56조 제2항 현행 확인은 law.go.kr 에서 별도 필요)"""
import json, os, re
import build_fees as bf
import build_column as bc
esc = bf.esc
SITE = "https://jeeinclinic.com"
URL = SITE + "/digestion/gastric-spasm/"
OUT = os.path.join(bf.ROOT, "digestion", "gastric-spasm", "index.html")

S_YEW = ("Yew KS 외. 성인 급성 복통의 평가와 진단. Am Fam Physician 2023", "https://pubmed.ncbi.nlm.nih.gov/37327158/")
S_CART = ("Cartwright SL, Knudson MP. 성인 급성 복통의 평가. Am Fam Physician 2008", "https://pubmed.ncbi.nlm.nih.gov/18441863/")
S_ABR = ("Abraham S 외. 담석의 수술적·비수술적 관리. Am Fam Physician 2014", "https://pubmed.ncbi.nlm.nih.gov/24866215/")
S_EASL = ("EASL 담석 임상진료지침. J Hepatol 2016", "https://doi.org/10.1016/j.jhep.2016.03.005")
S_TEN = ("Tenner S 외. ACG 급성 췌장염 진료지침. Am J Gastroenterol 2024", "https://doi.org/10.14309/ajg.0000000000002645")
S_MOAY = ("Moayyedi PM 외. ACG·CAG 소화불량 진료지침. Am J Gastroenterol 2017", "https://pubmed.ncbi.nlm.nih.gov/28631728/")
S_LEEK = ("Lee K 외. 기능성 소화불량 전 세계 유병률 메타분석. Sci Rep 2024", "https://doi.org/10.1038/s41598-024-54716-3")
S_YANG = ("Yang JW 외. 식후 불편 증후군에 대한 침 치료 무작위시험. Ann Intern Med 2020", "https://doi.org/10.7326/M19-2880")
S_PARK = ("박재연 외. 급성 소화불량에 대한 소상·은백 자락과 사관침 비교연구. 대한침구학회지 2010", "https://koreascience.kr/article/JAKO201029158647749.pdf")

PLEDGE = [
    ("병원 검사가 먼저인 경우를 알려 드립니다", "열이 나거나 구토가 계속되거나 피를 토하거나 검은 변을 보거나 쓰러질 것 같은 느낌이 있거나, 통증이 극심하거나 가슴 쪽 증상이 함께 있으면 한의원보다 응급실·병원 진료를 먼저 권해 드립니다."),
    ("통증의 원인을 먼저 가립니다", "‘위경련’이라고 부르는 통증은 담석·췌장염·위염·궤양 등 여러 질환에서 생길 수 있어, 받으신 초음파·혈액검사·위내시경 결과를 확인한 뒤 진료합니다."),
    ("치료 방법은 설명 후 정합니다", "한약·침·전자뜸·약침 중 필요한 방법을 진찰 후 설명드리고, 동의하신 뒤에 진행합니다."),
]

QA = [
    dict(q="위경련은 정확히 어떤 상태이고, 왜 생기나요?",
         paras=["위경련은 명치 부위가 갑자기 쥐어짜듯 아픈 증상을 흔히 부르는 말이며, 통증을 만드는 원인 질환은 위·담도·췌장·심장 등으로 다양합니다.",
                "미국가정의학회 정리는 윗배(명치) 통증의 원인으로 담도(담낭염·담석증·담관염), 심장(심근경색·심낭염), 위(식도염·위염·소화성 궤양), 췌장(췌장염·종양), 혈관(대동맥 박리·장간막 허혈) 질환을 들었습니다."],
         bullets=["급성 복통(7일 미만)은 응급실 방문의 최대 10%를 차지하고, 한 응급실 연구에서는 150가지가 넘는 원인이 진단되었습니다. 많은 순서는 급성 위장염 10.8%, 비특이적 복통 10.4%, 담석증 4.5%였습니다.",
                  "복통은 대부분 양성이지만, 응급실 환자의 최대 10%에서 중증이거나 수술이 필요한 원인이 있었다고 정리되었습니다."],
         after=["같은 ‘위경련’이어도 한 번 지나가고 마는 경우와 검사가 필요한 경우가 있어, 통증의 양상과 동반 증상으로 가려야 합니다."],
         srcs=[S_CART, S_YEW]),
    dict(q="위경련처럼 아플 때 병원이나 응급실을 먼저 가야 하는 경우는 언제인가요?",
         paras=["열이 나거나 구토가 계속되거나 피를 토하거나 검은 변을 보거나 쓰러질 것 같은 느낌이 있으면 응급실이나 병원 진료를 먼저 받아야 합니다."],
         bullets=["열이 나면서 통증이 몇 시간이 지나도 가라앉지 않음",
                  "구토가 계속됨",
                  "피를 토하거나 검은 변·피가 섞인 변을 봄",
                  "어지럽거나 쓰러질 것 같은 느낌이 있음",
                  "배가 딱딱해지고 만지거나 움직이기 어려울 만큼 통증이 극심함",
                  "명치 통증과 함께 가슴 통증이나 압박감이 있음",
                  "60세 이상에서 소화불량이 새로 시작됨"],
         after=["미국가정의학회 정리는 열, 오래 이어지는 구토, 실신 또는 실신 직전 상태, 위장관 출혈 징후가 있으면 수술이 필요하거나 응급인 원인을 시사한다고 했습니다. 2023년 정리는 혈압·맥박이 불안정한 상태, 복막염 징후, 진찰 소견에 비해 지나치게 심한 통증을 즉시 평가해야 할 신호로 들었고, 65세 이상은 복막염이 있어도 반발통이나 복부 근육 긴장이 나타날 가능성이 절반 수준이라고 했습니다.",
                "윗배 통증의 감별에는 심근경색·심낭염 같은 심장 원인도 포함되므로, 가슴 쪽 증상이 함께 있으면 심장 질환 평가가 먼저입니다. 미국·캐나다 소화기학회 공동 지침은 소화불량이 있는 60세 이상에게 상부 위장관 내시경을 권고했습니다(조건부 권고)."],
         srcs=[S_CART, S_YEW, S_ABR, S_MOAY]),
    dict(q="담석 때문에 위경련처럼 아플 수도 있나요?",
         paras=["담석이 담낭 출구를 막을 때 생기는 담석 산통은 명치나 오른쪽 윗배의 심한 통증으로 나타나 위경련과 구별하기 어려울 수 있고, 초음파로 확인합니다."],
         bullets=["미국가정의학회 정리에 따르면 담석 산통의 통증은 일정하게 이어지고 대개 중등도에서 심한 정도이며, 명치 또는 오른쪽 윗배에 생겨 1~5시간 지속된 뒤 서서히 가라앉습니다.",
                  "유럽간학회 지침은 담석 통증을 명치나 오른쪽 윗배의 반복되는 심한 통증으로, 최소 15~30분 지속되고 오른쪽 등이나 어깨로 퍼지며 진통제에 반응하는 것으로 기술했습니다(근거 수준 매우 낮음, 약한 권고).",
                  "처음 담석 산통을 겪은 환자의 90% 넘게 10년 안에 통증이 다시 생기고, 그중 3분의 2는 2년 안에 재발했습니다.",
                  "증상이 없는 담석은 연간 약 2%에서 증상이 생기며, 보통 경과를 지켜봅니다."],
         after=["통증이 이어지면서 열이 나거나 백혈구 수치가 높으면 급성 담낭염, 담석성 췌장염, 담관염을 의심해야 한다고 정리되었습니다. 증상이 있는 담석에는 복강경 담낭절제술이 표준 치료로 소개되므로, 담석이 확인되면 수술 여부를 외과·소화기내과와 먼저 상의하는 것이 좋습니다."],
         srcs=[S_ABR, S_EASL]),
    dict(q="급성 췌장염도 위경련처럼 느껴질 수 있나요?",
         paras=["급성 췌장염은 윗배 통증이 등으로 뻗는 양상으로 나타날 수 있어 위경련으로 오인하기 쉬우며, 혈액의 리파아제 검사로 확인합니다."],
         bullets=["미국소화기학회 지침의 급성 췌장염 진단은 윗배 통증, 혈청 아밀라아제 또는 리파아제가 정상 상한의 3배를 넘는 소견, 영상 소견 중 두 가지 이상일 때 내립니다.",
                  "미국가정의학회 정리는 리파아제가 정상 상한의 3배를 넘으면 췌장염을 시사하지만, 리파아제가 정상이어도 췌장염이 있을 수 있다고 했습니다.",
                  "같은 지침은 환자 대부분이 며칠 증상을 겪지만 약 5분의 1에서 췌장 괴사나 장기부전 같은 합병증이 생긴다고 정리했습니다."],
         after=["이 때문에 윗배 통증이 심하거나 등으로 뻗는 통증이 계속되면 한의원보다 병원 검사를 먼저 받아야 합니다."],
         srcs=[S_TEN, S_YEW]),
    dict(q="위경련이 반복되면 어떤 검사를 받나요?",
         paras=["반복되는 위경련은 복부 초음파, 혈액검사, 위내시경으로 담석·췌장염·위염·궤양 여부를 확인하는 것이 일반적이며, 검사 종류와 시기는 진료한 의사가 정합니다."],
         bullets=["복부 초음파: 오른쪽 윗배 통증에서 선택되는 영상 검사이며, 담석이 의심될 때 첫 영상 검사로 적절하다고 정리되었습니다.",
                  "혈액검사: 췌장염 확인을 위한 리파아제와, 간·담도 이상을 보는 혈액검사(전환효소·빌리루빈·알칼리 인산분해효소 등)를 시행합니다.",
                  "위내시경: 위염과 위궤양을 확인합니다. 궤양이 있으면 조직검사와 헬리코박터 검사가 이어집니다.",
                  "검사에서 원인 질환이 없는데 윗배 증상이 계속되면 기능성 소화불량일 수 있으며, 전 세계 성인의 약 8.4%(95% 신뢰구간 7.4–9.5%)에서 보고되었습니다."],
         links=[("위염 안내", "/digestion/gastritis/"), ("위궤양 안내", "/digestion/gastric-ulcer/"), ("소화불량 진료 과정 칼럼", "/columns/functional-dyspepsia-visit/"), ("소화불량 한약 임상시험 칼럼", "/columns/functional-dyspepsia-herbal/")],
         srcs=[S_CART, S_ABR, S_YEW, S_MOAY, S_LEEK]),
    dict(q="침 치료는 위경련에 어떤 연구가 있나요?",
         paras=["침 치료는 기능성 소화불량의 식후 불편 증후군에서 무작위 대조시험이, 급성 윗배 통증에서 소규모 비교연구가 있으며, 두 연구 모두 대상자 조건이 위경련과 같지는 않습니다."],
         tables=[("침 치료 연구 정리", ["자료", "내용", "해석할 점"], [
             ["Yang 2020 (식후 불편 증후군, 중국 5개 상급병원, 가짜침 대조 무작위시험 278명)", "소화불량 진단 기준(Rome IV)의 식후 불편 증후군이면서 1년 안에 내시경이 정상이었던 18~65세에게 20분씩 12회, 4주간 침 또는 가짜침을 시행했습니다. 4주 시점의 반응률(‘매우 호전’ 또는 ‘호전’ 응답)은 침군 83.0%, 가짜침군 51.6%였고(차이 31.4%p, 95% 신뢰구간 20.3–42.5), 세 가지 주요 증상이 모두 사라진 비율은 27.8% 대 17.3%였습니다(차이 10.5%p, 0.08–20.9). 치료 후 12주 추적에서도 효과가 유지되었고 중대한 이상반응은 보고되지 않았습니다.", "식후 포만감과 조기 만복이 중심인 유형이며 통증이 중심인 유형은 아닙니다. 내시경이 정상인 사람이 대상이라 궤양이나 담석이 있는 경우와 다릅니다. 저자들은 객관적 지표와 매일 측정이 없었던 점, 탈락률 18%, 시술자 눈가림이 불가능했던 점을 한계로 밝혔습니다."],
             ["박재연 외 2010 (급성 소화불량, 한방병원 입원 36명, 두 방법 비교연구)", "12시간 이내에 시작된 급성 윗배 통증과 명치 답답함이 있는 환자를 소상·은백 자락군과 합곡·태충 사관침군(15분 유침)에 18명씩 배정했습니다. 시술 15분 뒤 통증과 불편감의 시각 통증 척도(VAS)가 두 군 모두 유의하게 줄었고, 줄어든 정도에 두 군 차이는 없었습니다(통증 4.27 대 3.88, p=0.774).", "무치료나 가짜침 대조군이 없어 침 자체의 효과인지는 알 수 없습니다. 눈가림 언급이 없고 평가가 시술 15분 뒤 한 번이며, 입원 환자라 다른 치료를 통제하지 못했고 대상자가 적다는 점을 저자들이 한계로 밝혔습니다."]])],
         after=["한약을 쓴 소화불량 임상시험은 별도 칼럼에서 정리했습니다."],
         links=[("소화불량 한약 임상시험 칼럼", "/columns/functional-dyspepsia-herbal/")],
         srcs=[S_YANG, S_PARK]),
    dict(q="지인한의원에서는 어떻게 진료하나요?",
         paras=["지인한의원은 통증이 시작된 때와 지속 시간, 식사와의 관계, 통증이 퍼지는 부위, 동반 증상, 복용 중인 약, 받은 검사 결과를 여쭙고 배를 진찰한 뒤 병원 진료가 먼저 필요한지부터 판단합니다.",
                "응급 신호가 있거나 담석·췌장염·궤양 같은 원인이 의심되는데 아직 검사를 받지 않았다면 병원 검사를 먼저 권해 드립니다. 한의 진료가 적합하다고 판단되면 한약, 침, 전자뜸, 약침 중 환자분의 상태에 맞는 방법을 골라 설명드리며, 이 치료를 모두 한꺼번에 하는 것은 아닙니다.",
                "한의 치료는 배의 불편이라고 해서 배만 다루지 않고 위와 연결된 경락선상의 경혈에도 함께 사용합니다."],
         tables=[("지인한의원의 치료 방법", ["치료", "어떤 치료인가요", "진료 때 확인하는 것"], [
             ["한약", "진찰 결과에 따라 처방을 정하고 한의원 안에서 직접 달여 드리는 치료", "복용 중인 약과 영양제, 약재 알레르기 여부, 초음파·혈액검사·위내시경 결과"],
             ["침", "가는 침으로 배와 팔다리의 경혈을 자극하는 치료. 위와 연결된 경락선상의 경혈도 함께 선택", "항응고제 복용 여부, 복부 피부 상태, 멍이 잘 드는지"],
             ["전자뜸", "전기 열로 경혈 부위에 따뜻한 자극을 주는 치료. 연기가 나지 않는 방식이며, 침과 같이 경락선상의 경혈에 사용", "열감에 대한 반응, 피부 상태, 사용할 경혈의 위치"],
             ["약침", "한약재 추출 성분을 경혈에 주입하는 치료", "약재 알레르기 여부, 복용 중인 약"]])],
         after=["치료 반응과 경과는 사람마다 다르며 효과를 미리 단정할 수 없고, 어떤 치료도 설명을 듣고 동의하신 뒤에 진행합니다."],
         links=[("원내 탕전 칼럼", "/columns/herbal-decoction-inhouse/"), ("약침 안내", "/treatments/"), ("소화장애 안내", "/digestion/")],
         srcs=[]),
    dict(q="진료받을 때 무엇을 준비하면 좋은가요?",
         paras=["통증이 생긴 날짜와 시각, 지속 시간, 식사와의 관계를 메모하고, 복용 중인 약과 받으신 검사 결과지를 가져오시면 진료에 도움이 됩니다."],
         bullets=["증상 기록: 통증이 생긴 때, 얼마나 이어졌는지, 식사 전후인지, 통증이 퍼진 부위를 1~2주 적어 보세요.",
                  "동반 증상: 열, 구토, 대변 색 변화, 어지러움이 있었는지 알려 주세요.",
                  "복용 중인 약: 진통소염제, 아스피린, 항응고제, 위산 억제제, 영양제를 모두 알려 주세요.",
                  "검사 결과: 복부 초음파, 혈액검사, 위내시경, 헬리코박터 검사 결과가 있으면 가져오세요."],
         after=["통증이 심한 상태에서는 기록보다 진료가 먼저이며, 기록은 가라앉은 뒤 떠올려 적으셔도 됩니다."],
         links=[("위궤양 안내(진통소염제·아스피린 관련)", "/digestion/gastric-ulcer/")],
         srcs=[]),
]

GENERAL = [
    ("진료 예약은 어떻게 하나요?",
     "전화, 카카오톡 문의, 네이버 예약으로 가능합니다. 진료시간은 평일 9시 30분~20시 30분, 토요일 9시~15시입니다."),
]

SUMMARY5 = [
    "위경련은 명치가 갑자기 쥐어짜듯 아픈 증상을 부르는 말이며, 담석·췌장염·위염·궤양은 물론 심장 질환도 같은 자리에 통증을 만들 수 있습니다.",
    "열, 계속되는 구토, 피를 토함, 검은 변, 쓰러질 것 같은 느낌, 극심한 통증, 가슴 쪽 증상이 있으면 응급실이나 병원이 먼저입니다.",
    "담석 통증은 보통 1~5시간 이어지고 다시 생기기 쉬우며, 초음파로 확인합니다.",
    "반복되는 위경련은 초음파·혈액검사·위내시경으로 원인을 확인하는 것이 먼저이고, 이상이 없는데 증상이 계속되면 기능성 소화불량일 수 있습니다.",
    "지인한의원은 병원 검사 필요 여부를 먼저 살핀 뒤 한약·침·전자뜸·약침 중 필요한 방법을 설명드리고 동의하신 뒤에 진행합니다.",
]
INDIV = "위경련처럼 느껴지는 통증도 원인과 동반 증상, 복용 중인 약, 기존 검사 결과에 따라 확인할 것과 진료 방향이 달라질 수 있어 진찰 후 정합니다."
REFS_NOTE = "서식은 Vancouver(저자. 제목. 학술지. 연도;권(호):쪽. DOI. PMID)로 통일했습니다. 9편 중 3편이 2021년 이후 문헌이며, 침 연구는 식후 불편 증후군(중국, 무작위 대조시험)과 급성 소화불량(국내, 소규모 비교연구)을 대상으로 한 것입니다."
REFS = [
    dict(name="Acute abdominal pain in adults: evaluation and diagnosis", author="Yew KS, et al.", journal="American Family Physician", year="2023", url="https://pubmed.ncbi.nlm.nih.gov/37327158/",
         vancouver="Yew KS, George MK, Allred HB. Acute abdominal pain in adults: evaluation and diagnosis. Am Fam Physician. 2023;107(6):585-596. PMID: 37327158."),
    dict(name="Evaluation of acute abdominal pain in adults", author="Cartwright SL, Knudson MP", journal="American Family Physician", year="2008", url="https://pubmed.ncbi.nlm.nih.gov/18441863/",
         vancouver="Cartwright SL, Knudson MP. Evaluation of acute abdominal pain in adults. Am Fam Physician. 2008;77(7):971-978. PMID: 18441863."),
    dict(name="Surgical and nonsurgical management of gallstones", author="Abraham S, et al.", journal="American Family Physician", year="2014", url="https://pubmed.ncbi.nlm.nih.gov/24866215/",
         vancouver="Abraham S, Rivero HG, Erlikh IV, Griffith LF, Kondamudi VK. Surgical and nonsurgical management of gallstones. Am Fam Physician. 2014;89(10):795-802. PMID: 24866215."),
    dict(name="EASL Clinical Practice Guidelines on the prevention, diagnosis and treatment of gallstones", author="European Association for the Study of the Liver", journal="Journal of Hepatology", year="2016", doi="10.1016/j.jhep.2016.03.005",
         vancouver="European Association for the Study of the Liver (EASL). EASL Clinical Practice Guidelines on the prevention, diagnosis and treatment of gallstones. J Hepatol. 2016;65:146-181. doi:10.1016/j.jhep.2016.03.005."),
    dict(name="American College of Gastroenterology guidelines: management of acute pancreatitis", author="Tenner S, et al.", journal="American Journal of Gastroenterology", year="2024", doi="10.14309/ajg.0000000000002645",
         vancouver="Tenner S, Vege SS, Sheth SG, Sauer B, Yang A, Conwell DL, et al. American College of Gastroenterology guidelines: management of acute pancreatitis. Am J Gastroenterol. 2024;119(3):419-437. doi:10.14309/ajg.0000000000002645."),
    dict(name="ACG and CAG clinical guideline: management of dyspepsia", author="Moayyedi PM, et al.", journal="American Journal of Gastroenterology", year="2017", doi="10.1038/ajg.2017.154",
         vancouver="Moayyedi PM, Lacy BE, Andrews CN, Enns RA, Howden CW, Vakil N. ACG and CAG clinical guideline: management of dyspepsia. Am J Gastroenterol. 2017;112(7):988-1013. doi:10.1038/ajg.2017.154. PMID: 28631728."),
    dict(name="Global prevalence of functional dyspepsia according to Rome criteria, 1990-2020: a systematic review and meta-analysis", author="Lee K, et al.", journal="Scientific Reports", year="2024", doi="10.1038/s41598-024-54716-3",
         vancouver="Lee K, Kwon CI, Yeniova AO, Koyanagi A, Jacob L, Smith L, et al. Global prevalence of functional dyspepsia according to Rome criteria, 1990-2020: a systematic review and meta-analysis. Sci Rep. 2024;14(1):4172. doi:10.1038/s41598-024-54716-3. PMID: 38378941."),
    dict(name="Effect of acupuncture for postprandial distress syndrome: a randomized clinical trial", author="Yang JW, et al.", journal="Annals of Internal Medicine", year="2020", doi="10.7326/M19-2880",
         vancouver="Yang JW, Wang LQ, Zou X, Yan SY, Wang Y, Zhao JJ, et al. Effect of acupuncture for postprandial distress syndrome: a randomized clinical trial. Ann Intern Med. 2020;172(12):777-785. doi:10.7326/M19-2880. PMID: 32422066."),
    dict(name="급성 소화불량에 대한 少商(LU11)·隱白(SP1) 刺絡과 四關(LI4 and LR3)鍼의 효과 비교연구", author="박재연 외", journal="대한침구학회지", year="2010", url="https://koreascience.kr/article/JAKO201029158647749.pdf",
         vancouver="박재연, 김민석, 전재천, 황희상, 정기훈, 이태호, 외. 급성 소화불량에 대한 少商(LU11)·隱白(SP1) 刺絡과 四關(LI4 and LR3)鍼의 효과 비교연구. 대한침구학회지. 2010;27(1):129-135."),
]

LEAD = ("위경련은 명치가 갑자기 쥐어짜듯 아픈 증상을 부르는 말이며, 담석·췌장염·위염·궤양은 물론 심장 질환까지 같은 자리에 통증을 만들 수 있어 원인 확인이 먼저입니다. "
        "열·구토·토혈·검은 변 같은 신호가 있으면 병원 진료가 먼저이고, 지인한의원은 이를 살핀 뒤 한약·침·전자뜸·약침 중 필요한 방법을 설명드립니다.")


def build():
    src = open(bf.TEMPLATE, encoding="utf-8").read()
    he = src.index("</head>")
    head = src[:he]
    title = "위경련 — 명치 통증의 원인, 병원 먼저 가야 하는 경우, 담석·췌장염 감별, 침 연구, 진료 안내 | 부천 지인한의원"
    desc = "위경련(명치가 쥐어짜듯 아픈 증상)의 원인 질환, 응급·병원 진료가 먼저인 경우, 담석 산통과 급성 췌장염 감별, 반복될 때의 검사, 침 임상연구와 지인한의원의 한약·침·전자뜸·약침 진료 방법을 근거 문헌과 함께 설명합니다."
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(title), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), head, count=1)
    head = head.replace("https://jeeinclinic.com/clinic/parking/", URL)
    head = head.replace("</style>", "  /* CRAMP:START */" + bf.CSS + bc.EXTRA_CSS + "  /* CRAMP:END */\n</style>", 1)
    faq_items = [(d["q"], bc.a_text(d["paras"], d.get("bullets", []), d.get("steps", [])) + (" " + " ".join(d["after"]) if d.get("after") else "")) for d in QA] + list(GENERAL)
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_items]}
    mwp = {"@context": "https://schema.org", "@type": "MedicalWebPage", "@id": URL + "#webpage", "url": URL,
           "name": "위경련 — 명치 통증의 원인, 병원 먼저 가야 하는 경우, 담석·췌장염 감별, 침 연구, 진료 안내", "inLanguage": "ko",
           "publisher": {"@id": SITE + "/#clinic"}, "isPartOf": {"@id": SITE + "/#website"},
           "about": {"@type": "MedicalCondition", "name": "위경련", "alternateName": ["stomach cramp", "epigastric pain", "명치 통증", "급성 윗배 통증"]},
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
  <div class="eyebrow">내과 · 소화장애 · 위경련</div>
  <h1>명치가 갑자기 쥐어짜듯 아픈 일이<br><em style="font-style:normal;color:var(--seal)">반복되시나요?</em></h1>
  <p class="lead concl">%s</p>
  <figure class="fig" style="margin:0 0 18px"><img src="/images/gastric-spasm-illustration.webp" alt="부천한의원 위경련" width="1200" height="675" loading="lazy" style="width:100%%;height:auto;border-radius:14px;display:block"><figcaption style="font-size:12.5px;color:var(--ink-soft);margin-top:6px;text-align:center">※ 이해를 돕기 위한 일러스트입니다.</figcaption></figure>
  <h2 class="h2b" style="margin-top:26px">진료의 기본 원칙</h2>
  <div class="pledge">%s</div>
  <h2 class="h2b" style="margin-top:30px">위경련 Q&amp;A</h2>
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
  <div class="sib"><a href="/digestion/gastric-spasm/" aria-current="page">위경련</a><a href="/digestion/gastric-ulcer/">위궤양</a><a href="/digestion/gastritis/">위염</a><a href="/digestion/ibs/">과민성대장증후군</a><a href="/digestion/">소화장애</a></div>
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
