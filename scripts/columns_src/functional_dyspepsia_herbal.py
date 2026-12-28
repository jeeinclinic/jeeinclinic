# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build_column as bc

TITLE = "소화불량에 육군자탕·평위산을 6주 복용한 임상시험 결과는? — 한국한의학연구원 다기관 무작위대조시험으로 본 한약과 소화불량"
S_LEE27 = ("Lee B 외, 육군자탕·평위산 기능성 소화불량 다기관 무작위대조시험, J Ethnopharmacol 2027", "https://doi.org/10.1016/j.jep.2026.122335")
S_LEE23 = ("Lee B 외, 육군자탕 기능성 소화불량 임상시험 계획서, Healthcare 2023", "https://doi.org/10.3390/healthcare11101456")
S_LEEK = ("Lee K 외, 기능성 소화불량 전 세계 유병률 메타분석, Sci Rep 2024", "https://doi.org/10.1038/s41598-024-54716-3")
S_OH = ("Oh JH 외, 한국 기능성 소화불량 임상 진료지침, J Neurogastroenterol Motil 2020", "https://doi.org/10.5056/jnm19209")
S_HAN = ("한아람 외, 기능성 소화불량 환자의 한약 투여 안전성, 대한한방내과학회지 2023", "https://doi.org/10.22246/jikm.2023.44.4.635")

QA = [
 dict(q="기능성 소화불량은 어떤 병이고, 얼마나 흔한가요?",
  paras=["기능성 소화불량은 내시경 검사에서 원인이 될 만한 이상이 없는데도 식후 더부룩함, 이른 포만감, 명치 통증이나 쓰림이 반복되는 상태입니다.",
         "진단 기준인 로마 IV 기준은 이런 증상이 진단 6개월 전부터 시작되어 최근 3개월 동안 이어질 것을 요구합니다."],
  bullets=["성인 인구를 조사한 연구 44편(256,915명)을 합친 메타분석에서 전 세계 유병률은 8.4%(95% 신뢰구간 7.4–9.5%)였고, 로마 IV 기준으로는 6.8%(5.8–7.9%)였습니다.",
           "국내 한의 의료기관의 2021년 외래 환자 진료 순위에서 기능성 소화불량은 8위였습니다(건강보험심사평가원 통계, 임상시험 계획서 인용)."],
  after=["대한소화기기능성질환·운동학회 진료지침은 양방 치료로 위산 억제제(강한 권고, 근거 수준 높음)와 위장관 운동 촉진제(강한 권고, 근거 수준 중등도), 헬리코박터 제균(약한 권고, 근거 수준 높음)을 다루고 있습니다. 아래에서 소개하는 임상시험은 이런 약과 직접 비교한 연구가 아니라, 식이 관리만 받은 일반 관리군과 비교한 연구입니다."],
  srcs=[S_LEEK, S_OH, S_LEE23]),
 dict(q="육군자탕과 평위산은 어떤 한약이고, 임상시험은 어떻게 설계되었나요?",
  paras=["육군자탕과 평위산은 소화불량에 널리 쓰는 한약 처방이며, 한국한의학연구원 연구팀이 두 처방을 일반 관리군과 비교하는 다기관 임상시험을 했습니다."],
  bullets=["육군자탕은 인삼, 백출, 복령, 반하, 진피, 대추, 생강, 감초 8가지 약재로 구성되며, 일본에서는 릿쿤시토, 중국에서는 리우쥔쯔탕이라고 부릅니다.",
           "평위산은 창출, 진피, 후박, 감초, 생강, 대추 6가지 약재로 구성됩니다.",
           "시험에는 경희대, 세명대, 대전대 한방병원 등 여러 기관이 참여했습니다."],
  tables=[("임상시험 설계(연구 계획서 기준)", ["항목", "내용"], [
      ["연구 형태", "다기관, 평가자 눈가림, 무작위 배정, 3군 병행 비교"],
      ["참여자", "만 19~75세, 로마 IV 기준 기능성 소화불량 140명 (소화불량 정도 100mm 척도에서 40 이상)"],
      ["군 구성", "육군자탕 56명, 평위산 56명, 일반 관리군 28명"],
      ["복용 기간·방법", "6주. 육군자탕 3.0g 하루 2회, 평위산 2.18g 하루 3회 (제약사 제조 과립제)"],
      ["일반 관리군", "한약 없이 소화불량 식이 지침 교육을 받음 (모든 군이 같은 식이 지침 교육을 받음)"],
      ["평가 시점", "0, 3, 6, 9, 24주"],
      ["주 평가 항목", "6주 시점의 총 소화불량 증상 점수(TDS)"]])],
  srcs=[S_LEE23, S_LEE27]),
 dict(q="임상시험에서 소화불량 증상 점수는 어떻게 달라졌나요?",
  paras=["6주 시점의 총 소화불량 증상 점수는 육군자탕 군과 평위산 군 모두 일반 관리군보다 통계적으로 유의하게 낮았다고 보고되었습니다."],
  bullets=["일반 관리군과의 평균 차이는 육군자탕 군 −1.63점(95% 신뢰구간 −2.94~−0.31), 평위산 군 −1.55점(−2.98~−0.12)이었습니다.",
           "총 소화불량 증상 점수는 계획서에 따르면 8가지 증상(식후 더부룩함, 이른 포만감, 명치 통증이나 쓰림, 메스꺼움, 구토, 트림 등)을 각각 0~3점으로 평가한 합계입니다.",
           "육군자탕 군과 평위산 군 사이의 유의한 차이는 없었습니다.",
           "식욕과 관련된 호르몬인 그렐린의 변화도 탐색적으로 분석했습니다."],
  after=["저자들은 비교 대상이 위약(가짜 약)이 아니라 일반 관리군이었다는 점을 연구의 한계로 언급했습니다. 위약 효과를 따로 가려낸 결과는 아니라는 뜻입니다."],
  srcs=[S_LEE27]),
 dict(q="한약을 먹는 동안 이상반응은 없었나요?",
  paras=["임상시험 초록에는 6주 복용 동안 치료와 관련된 심각한 이상반응이 보고되지 않았고 복약 순응도는 92%를 넘었다고 되어 있습니다."],
  after=["다른 연구도 있습니다. 기능성 소화불량으로 입원한 환자 128명을 분석한 국내 후향 연구에서는 약인성 간손상이 2건(1.56%) 보고되었고, 두 환자 모두 다른 약을 함께 복용하고 있었습니다. 그래서 한약을 처방하기 전에 복용 중인 약을 확인합니다."],
  links=[("한약과 간 칼럼 보기", "/columns/herbal-liver/")],
  srcs=[S_LEE27, S_HAN]),
 dict(q="이 연구 결과가 지금 소화불량이 있는 나에게도 그대로 해당되나요?",
  paras=["연구 대상은 내시경 등에서 기질적 원인이 없다고 확인된 기능성 소화불량 환자였기 때문에, 모든 소화불량에 그대로 해당한다고 볼 수는 없습니다."],
  bullets=["계획서의 제외 기준에는 최근 1년 안의 소화성 궤양·위장관 암·염증성 장질환이 들어 있었습니다.",
           "체중 감소, 혈변, 삼킴 곤란, 계속되는 구토 같은 경고 증상이 있는 사람도 제외되었습니다.",
           "불안·우울 척도(HADS)에서 우울 점수 11점 이상이거나 진단된 정신질환이 있는 사람, 심한 간·신장 질환자, 임신·수유 중인 사람도 제외되었습니다.",
           "연구에서 쓴 약은 제약회사에서 만든 과립제여서, 한의원에서 개인별로 지어 달이는 탕약의 결과를 그대로 보여 주는 연구는 아닙니다."],
  after=["위의 경고 증상이 있다면 한약을 시작하기 전에 먼저 검사가 필요합니다."],
  srcs=[S_LEE23]),
 dict(q="지인한의원에서는 소화불량 한약을 어떻게 처방하나요?",
  paras=["지인한의원은 소화불량 증상과 복용 중인 약, 지금까지 받은 검사를 확인한 뒤 한약을 처방하고, 한약은 원내에서 직접 달입니다.",
         "이은혜 대표원장은 2010년 개원 이후 부천 중동에서 16년째 진료하고 있습니다."],
  tables=[("소화불량 한약 처방 전후 확인 단계", ["단계", "확인 내용", "준비해 오실 것"], [
      ["진찰", "증상(더부룩함, 이른 포만감, 명치 통증 등), 시작 시기, 식사 습관, 지금까지 받은 검사", "위내시경 결과가 있으면 지참"],
      ["복용 중인 약 확인", "양약과 영양제의 이름·용량·기간", "처방전 또는 약 봉투, 영양제 사진"],
      ["처방과 탕전", "진찰 결과에 따라 처방을 정하고 원내에서 달임", "-"]])],
  bullets=["위내시경 검사를 받은 적이 없거나 경고 증상이 있으면 검사를 먼저 권해 드립니다.",
           "복용 중 불편한 점이 생기면 방문하시거나 연락해 주세요."],
  links=[("원내 탕전 칼럼 보기", "/columns/herbal-decoction-inhouse/")]),
]

REFS = [
 dict(name="Yukgunja-tang and Pyeongwi-san improve functional dyspepsia and modulate ghrelin dynamics: a multicenter randomized controlled trial", author="Lee B, et al.", journal="Journal of Ethnopharmacology", year="2027", doi="10.1016/j.jep.2026.122335",
  vancouver="Lee B, Ha NY, Kwon OJ, Park HJ, Kim AR, Lee H, et al. Yukgunja-tang and Pyeongwi-san improve functional dyspepsia and modulate ghrelin dynamics: a multicenter randomized controlled trial. J Ethnopharmacol. 2027;373. doi:10.1016/j.jep.2026.122335. PMID: 42637062."),
 dict(name="Herbal Medicine Yukgunja-Tang for Functional Dyspepsia: A Protocol for a Randomized, Controlled, Multicenter Clinical Trial", author="Lee B, et al.", journal="Healthcare", year="2023", doi="10.3390/healthcare11101456",
  vancouver="Lee B, Ha NY, Park HJ, Kim AR, Kwon OJ, Cho JH, et al. Herbal Medicine Yukgunja-Tang for Functional Dyspepsia: A Protocol for a Randomized, Controlled, Multicenter Clinical Trial. Healthcare (Basel). 2023;11(10):1456. doi:10.3390/healthcare11101456. PMID: 37239742."),
 dict(name="기능성 소화불량 환자의 간 기능에 대한 한약 투여의 안전성: 단일 센터 후향적 연구", author="한아람 외", journal="대한한방내과학회지", year="2023", doi="10.22246/jikm.2023.44.4.635",
  vancouver="한아람, 금창열, 윤채림, 최수현, 정다희, 정나현, 외. 기능성 소화불량 환자의 간 기능에 대한 한약 투여의 안전성: 단일 센터 후향적 연구. 대한한방내과학회지. 2023;44(4):635-644. doi:10.22246/jikm.2023.44.4.635."),
 dict(name="Global prevalence of functional dyspepsia according to Rome criteria, 1990-2020: a systematic review and meta-analysis", author="Lee K, et al.", journal="Scientific Reports", year="2024", doi="10.1038/s41598-024-54716-3",
  vancouver="Lee K, Kwon CI, Yeniova AO, Koyanagi A, Jacob L, Smith L, et al. Global prevalence of functional dyspepsia according to Rome criteria, 1990-2020: a systematic review and meta-analysis. Sci Rep. 2024;14(1):4172. doi:10.1038/s41598-024-54716-3. PMID: 38378941."),
 dict(name="Clinical Practice Guidelines for Functional Dyspepsia in Korea", author="Oh JH, et al.", journal="Journal of Neurogastroenterology and Motility", year="2020", doi="10.5056/jnm19209",
  vancouver="Oh JH, Kwon JG, Jung HK, Tae CH, Song KH, Kang SJ, et al. Clinical Practice Guidelines for Functional Dyspepsia in Korea. J Neurogastroenterol Motil. 2020;26(1):29-50. doi:10.5056/jnm19209. PMID: 31917913."),
]

CFG = dict(
 slug="functional-dyspepsia-herbal", date="2026-12-28", reviewed="2026-12-28", topic="소화불량", crumb="소화불량 한약",
 title_tag=TITLE + " | 부천 지인한의원 원장 칼럼",
 desc="기능성 소화불량 140명을 대상으로 육군자탕·평위산을 6주 복용시킨 한국한의학연구원 다기관 임상시험의 설계, 증상 점수 변화, 이상반응 보고를 정리하고 한약 처방 전 확인 단계를 안내합니다.",
 h1_plain=TITLE,
 h1_html='소화불량에 육군자탕·평위산을<br><em style="font-style:normal;color:var(--seal)">6주 복용한 임상시험 결과는?</em><span style="display:block;font-size:14px;font-weight:500;color:var(--ink-soft);margin-top:8px">한국한의학연구원 다기관 무작위대조시험으로 본 한약과 소화불량</span>',
 patient_q="내시경은 괜찮다는데 식사 후에 계속 더부룩하고 명치가 답답합니다. 소화불량에 한약을 먹으면 어떤가요?",
 lead="내시경 검사에서 이상이 없는 소화불량(기능성 소화불량) 환자 140명을 대상으로 육군자탕 또는 평위산을 6주 복용하게 한 한국한의학연구원 다기관 임상시험에서, 두 군 모두 일반 관리군보다 총 소화불량 증상 점수가 유의하게 낮았다고 보고되었습니다. 이 칼럼은 연구 설계와 결과, 보고된 이상반응, 연구의 한계를 정리하고, 지인한의원의 한약 처방 전 확인 단계를 안내합니다.",
 fig=("/images/column-functional-dyspepsia-herbal.webp", "부천한의원 소화불량 한약", 1200, 675, "※ 이해를 돕기 위한 일러스트입니다."),
 qa=QA,
 summary5=["내시경에서 원인을 찾지 못한 소화불량을 기능성 소화불량이라고 하며, 성인의 약 7~8%에서 나타난다고 보고됩니다.",
           "한국한의학연구원 임상시험에서 육군자탕과 평위산을 6주 복용한 두 군 모두 일반 관리군보다 증상 점수가 낮았습니다.",
           "비교 대상이 위약이 아니었고 연구에서 쓴 약이 과립제였다는 점은 함께 알아 두셔야 합니다.",
           "체중이 줄거나 피가 섞인 변, 삼킴 곤란이 있으면 한약보다 먼저 검사가 필요합니다.",
           "복용 중인 약과 영양제, 위내시경 결과를 가져오시면 처방 전 확인이 정확해집니다."],
 indiv="소화불량의 원인과 양상, 복용 중인 약, 체질에 따라 처방과 복용 기간이 달라지므로, 진찰 후 개인별로 정합니다.",
 refs_note="서식은 Vancouver(저자. 제목. 학술지. 연도;권(호):쪽. DOI. PMID)로 통일했습니다. 5편 중 4편이 2023년 이후 문헌입니다. 임상시험 결과 논문은 초록 기준으로 정리했습니다.",
 refs=REFS,
 about={"@type": "MedicalCondition", "name": "기능성 소화불량", "alternateName": ["functional dyspepsia", "소화불량", "비궤양성 소화불량"]},
 list_title="소화불량에 육군자탕·평위산을 6주 복용한 임상시험 결과는?",
 list_summary="기능성 소화불량 140명을 대상으로 한 한국한의학연구원 다기관 무작위대조시험의 설계와 증상 점수 변화, 이상반응 보고를 정리하고 한약 처방 전 확인 단계를 안내합니다.",
)
if __name__ == "__main__":
    bc.build(CFG)
