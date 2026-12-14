# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build_column as bc

TITLE = "한약, 양약·영양제와 함께 먹어도 간에 괜찮을까요? — 국내 연구로 본 한약 간손상 빈도와 복용 전후 간수치 확인"
S_LEE = ("Lee NH 외, 한국 한약 간손상 위험 메타분석, Integr Med Res 2021", "https://doi.org/10.1016/j.imr.2020.100705")
S_YANG = ("Yang T 외, 한약 사용과 약인성 간손상 전국 코호트, Front Pharmacol 2025", "https://doi.org/10.3389/fphar.2025.1498124")
S_BAE = ("배수현 외, 한·양방 약물 병용 간 기능 안전성 평가, 대한한방내과학회지 2013", "https://koreascience.kr/article/JAKO201321241028535.page")
S_SEO = ("서형범 외, 한약복용이 입원환자 간 기능에 미치는 영향, 대한한방내과학회지 2019", "https://doi.org/10.22246/jikm.2019.40.6.1145")
S_HAN = ("한아람 외, 기능성 소화불량 환자의 한약 투여 안전성, 대한한방내과학회지 2023", "https://doi.org/10.22246/jikm.2023.44.4.635")

QA = [
 dict(q="한약을 먹으면 간에 무리가 가나요?",
  paras=["한약으로 인한 간손상은 국내 연구에서 드물게 보고되었습니다. 한국에서 시행된 연구 9편(8,625명)을 합친 메타분석에서 발생률은 0.49%(95% 신뢰구간 0.33–0.74%)였습니다."],
  bullets=["외래 환자 436명(연구 3편)에서는 0.03%, 입원 환자 8,189명(연구 6편)에서는 0.62%였습니다.",
           "약인성 간손상으로 진단받은 국내 67만 2,411명의 건강보험 청구자료를 분석한 2025년 연구에서, 한방 의료기관 방문과 한약 처방 시기의 상대 위험도는 각각 1.01과 0.99였습니다.",
           "같은 연구에서 간질환이 있는 환자는 위험이 소폭 높아진 것으로 나타났습니다. 그래서 처방 전에 간 상태를 확인합니다."],
  srcs=[S_LEE, S_YANG]),
 dict(q="양약과 영양제를 많이 먹고 있는데, 한약과 같이 먹어도 되나요?",
  paras=["복용 중인 약과 영양제를 모두 확인한 뒤 처방하면 함께 복용할 수 있고, 약이 많을수록 확인할 내용도 늘어납니다. 한방병원 입원환자 69명이 한약과 양약을 함께 복용한 연구에서 약인성 간손상은 한 건도 없었습니다.",
         "이 연구에서 약 4주 뒤 재검사 때 일부 간수치가 소폭 오른 환자가 3명(4.3%) 있었고, 모두 정상 상한의 2배 미만이었습니다."],
  after=["반대로 기능성 소화불량 입원환자 128명을 분석한 2023년 연구에서는 약인성 간손상 2건(1.56%)이 보고되었고, 두 환자 모두 다른 약을 함께 복용하고 있었습니다. 복용 약 목록을 먼저 확인하는 이유입니다."],
  srcs=[S_BAE, S_HAN]),
 dict(q="한약을 처방받으려면 진료 때 무엇을 가져가면 되나요?",
  paras=["약 이름과 용량이 보이는 처방전이나 약 봉투, 영양제 사진, 최근 건강검진의 간수치(AST·ALT) 세 가지를 가져오시면 가장 정확하게 확인할 수 있습니다."],
  bullets=["병원·약국 처방전이나 약 봉투: 복용 중인 약의 이름, 용량, 기간을 알 수 있습니다.",
           "영양제와 건강기능식품: 병이나 상자를 찍은 사진도 괜찮습니다.",
           "최근 건강검진이나 혈액검사 결과: 간수치(AST, ALT)가 적힌 부분이면 충분합니다."],
  after=["처방전이 있으면 한약을 구성할 때 조심할 부분을 미리 살필 수 있습니다."]),
 dict(q="한약 복용 전후 간수치 검사는 어떻게 하나요?",
  paras=["지인한의원에서는 한약 복용 전과 후로 나누어 간수치 혈액검사를 하고 두 결과를 비교합니다. 이미 최근 검사 결과를 알고 계시면 그 수치를 알려 주시면 됩니다."],
  after=["복용 전후 검사를 비교하는 방법은 한방병원에서도 쓰고 있습니다. 부산대 한방병원에서 입원환자 54명을 분석한 연구에서는 한약 복용 전후 간기능 검사를 비교했고, 약인성 간손상으로 진단된 환자는 없었습니다."],
  srcs=[S_SEO]),
 dict(q="이미 간수치가 높으면 한약을 못 먹나요?",
  paras=["간수치가 높다고 해서 일률적으로 한약을 드실 수 없는 것은 아닙니다. 원인을 먼저 확인하고, 수치와 복용 중인 약을 함께 보면서 처방을 신중하게 정합니다."],
  bullets=["간질환이 있는 환자에서 위험이 소폭 높아졌다는 2025년 전국 연구 결과가 있어, 이 경우에는 확인 절차를 더 꼼꼼히 거칩니다.",
           "검사 결과가 있으면 진료 때 꼭 알려 주세요."],
  srcs=[S_YANG]),
 dict(q="지인한의원은 한약을 처방하기 전에 무엇을 확인하나요?",
  paras=["지인한의원은 복용 중인 약 목록을 확인한 뒤 처방하고, 한약 복용 전후의 간수치를 비교합니다. 이은혜 대표원장은 2010년 개원 이후 부천 중동에서 16년째 진료하고 있습니다."],
  tables=[("한약 처방 전후 확인 절차", ["단계", "확인 내용", "준비해 오실 것"], [
      ["처방 전", "복용 중인 양약과 영양제의 이름·용량·기간", "처방전 또는 약 봉투, 영양제 사진"],
      ["복용 전 검사", "간수치(AST·ALT) 기준값 확인", "최근 검사 결과가 있으면 지참, 없으면 원내 검사"],
      ["복용 후 검사", "복용 전 수치와 비교", "원내 검사 또는 다른 곳 검사 결과"]])]),
]

REFS = [
 dict(name="Risk levels of herb-induced liver injury in Korea: from a meta-analysis", author="Lee NH, et al.", journal="Integrative Medicine Research", year="2021", doi="10.1016/j.imr.2020.100705",
  vancouver="Lee NH, Lee GY, Park CR, Kim SK, Ahn YC, Cho JH, et al. Risk levels of herb-induced liver injury in Korea: from a meta-analysis. Integr Med Res. 2021;10(3):100705. doi:10.1016/j.imr.2020.100705. PMID: 33665093."),
 dict(name="Exploring the association between herbal medicine usage and drug-induced liver injury: insights from a nationwide population-based cohort study using SCCS in South Korea", author="Yang T, et al.", journal="Frontiers in Pharmacology", year="2025", doi="10.3389/fphar.2025.1498124",
  vancouver="Yang T, Ahn J, Won S, Lee S. Exploring the association between herbal medicine usage and drug-induced liver injury: insights from a nationwide population-based cohort study using SCCS in South Korea. Front Pharmacol. 2025;16:1498124. doi:10.3389/fphar.2025.1498124. PMCID: PMC11813889."),
 dict(name="한방병원 입원환자의 한·양방 약물 병용에 따른 간 기능 안전성 평가: 전향적 관찰연구", author="배수현 외", journal="대한한방내과학회지", year="2013", url="https://koreascience.kr/article/JAKO201321241028535.page",
  vancouver="배수현, 박상은, 강창완, 홍상훈. 한방병원 입원환자의 한·양방 약물 병용에 따른 간 기능 안전성 평가: 전향적 관찰연구. 대한한방내과학회지. 2013;34(2):192-203."),
 dict(name="한약복용이 한방병원 입원환자의 간 기능에 미치는 영향에 대한 후향적 관찰", author="서형범 외", journal="대한한방내과학회지", year="2019", doi="10.22246/jikm.2019.40.6.1145",
  vancouver="서형범, 서희정, 심소현, 이찬, 조임학, 한창우, 외. 한약복용이 한방병원 입원환자의 간 기능에 미치는 영향에 대한 후향적 관찰. 대한한방내과학회지. 2019;40(6):1145-1151. doi:10.22246/jikm.2019.40.6.1145."),
 dict(name="기능성 소화불량 환자의 간 기능에 대한 한약 투여의 안전성: 단일 센터 후향적 연구", author="한아람 외", journal="대한한방내과학회지", year="2023", doi="10.22246/jikm.2023.44.4.635",
  vancouver="한아람, 금창열, 윤채림, 최수현, 정다희, 정나현, 외. 기능성 소화불량 환자의 간 기능에 대한 한약 투여의 안전성: 단일 센터 후향적 연구. 대한한방내과학회지. 2023;44(4):635-644. doi:10.22246/jikm.2023.44.4.635."),
]

CFG = dict(
 slug="herbal-liver", date="2026-12-10", reviewed="2026-12-14", topic="한약상담", crumb="한약 상담",
 title_tag=TITLE + " | 부천 지인한의원 원장 칼럼",
 desc="한약과 간손상: 국내 메타분석 9편(8,625명)의 발생률 0.49%, 전국 청구자료 분석, 양약 병용 연구를 정리하고, 한약 복용 전후 간수치 확인 방법을 안내합니다.",
 h1_plain=TITLE,
 h1_html='한약, 양약·영양제와 함께 먹어도<br><em style="font-style:normal;color:var(--seal)">간에 괜찮을까요?</em><span style="display:block;font-size:14px;font-weight:500;color:var(--ink-soft);margin-top:8px">국내 연구로 본 한약 간손상 빈도와 복용 전후 간수치 확인</span>',
 patient_q="기운이 없어서 한약이 먹고 싶은데, 먹고 있는 양약과 영양제가 많아서 간에 무리가 없을지 고민입니다. 한약 먹어도 될까요?",
 lead="한약으로 인한 간손상은 국내 연구에서 드물게 보고되었고, 복용 중인 약 기록과 간수치를 확인하면서 복용하면 필요 이상으로 걱정하지 않으셔도 됩니다. 양약과 영양제를 많이 드시는 분은 처방전과 영양제 목록을 먼저 확인하고, 한약 복용 전후의 간수치 혈액검사를 비교합니다. 이 칼럼은 국내 연구 5편으로 한약 간손상의 빈도와 병용할 때 확인할 점을 정리했습니다.",
 fig=("/images/column-herbal-energy.webp", "한약을 마시는 여러 세대 가족을 그린 일러스트"),
 qa=QA,
 summary5=["한약으로 인한 간손상은 국내 연구에서 드물게 보고되었습니다(0.49%).",
           "드시는 약과 영양제가 많을수록 처방 전에 목록을 꼼꼼히 확인합니다.",
           "처방전이나 약 봉투, 영양제 사진, 최근 간수치 결과를 가져오시면 정확합니다.",
           "지인한의원에서는 한약 복용 전과 후에 간수치 검사를 비교할 수 있습니다.",
           "간수치가 이미 높거나 간질환이 있으면 먼저 말씀해 주세요."],
 indiv="간 상태와 복용 중인 약, 나이와 체질에 따라 사람마다 반응이 다르므로, 진찰과 검사 결과를 본 뒤 처방을 정합니다.",
 refs_note="서식은 Vancouver(저자. 제목. 학술지. 연도;권(호):쪽. DOI. PMID/PMCID)로 통일했습니다. 5편 중 3편이 2021년 이후 문헌입니다.",
 refs=REFS,
 about={"@type": "MedicalCondition", "name": "약인성 간손상(한약 포함)", "alternateName": ["drug-induced liver injury", "herb-induced liver injury", "한약 간독성"]},
 list_title="한약, 양약·영양제와 함께 먹어도 간에 괜찮을까요?",
 list_summary="국내 메타분석(0.49%)과 전국 청구자료 분석, 양약 병용 연구로 한약 간손상 빈도를 정리하고, 복용 전후 간수치 확인 방법을 안내합니다.",
)
if __name__ == "__main__":
    bc.build(CFG)
