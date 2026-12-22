# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build_column as bc

TITLE = "봉침은 얼마나 아픈가요? 비용은 얼마인가요? — 시술 뒤 반응 연구와 비급여 비용 안내 기준"
S_BAE = ("Bae IH 외, 봉독약침 입원환자 이상반응 후향 차트 연구, Toxins 2022", "https://mdpi.com/2072-6651/14/10/662")
S_KIM = ("Kim K 외, 한국 봉침 이상반응 설문 연구, Toxins 2021", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8780070")
S_LEE = ("Lee EJ 외, 봉침 과민반응 발생률, Front Pharmacol 2020", "https://www.frontiersin.org/journals/pharmacology/articles/10.3389/fphar.2020.545555/pdf")
S_PARK = ("Park JH 외, 봉침 위험 체계적 문헌고찰·메타분석, PLoS One 2015", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4440710")
S_JANG = ("Jang S, Kim KH, 봉침 효과·이상반응 무작위시험 체계적 문헌고찰, Toxins 2020", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7551670")

QA = [
 dict(q="봉침은 얼마나 아픈가요?",
  paras=["봉침의 통증 정도를 수치로 비교한 연구는 확인하지 못했고, 주사하는 순간의 자극과 이후 시술 부위 반응은 사람마다 다릅니다.",
         "연구에서는 통증보다 시술 부위의 가려움, 붉어짐, 부기가 더 자주 보고되었으며, 아래 표는 그 연구들을 정리한 것입니다."],
  tables=[("봉침 뒤 반응을 다룬 연구", ["연구", "대상", "시술 부위 반응 결과"], [
      ["Bae 2022", "입원 환자 4,821명, 시술 62,413회", "가려움 92명, 붉어짐 73명, 국소 부기 28명, 국소 통증 1명이 보고되었고, 증상은 24~552시간(평균 약 63시간) 사이에 모두 회복되었습니다."],
      ["Kim 2021", "침 치료 경험자 온라인 설문 468명", "약침 뒤 이상반응은 13.0%에서 보고되었고, 봉침을 맞은 군 16.7%와 그 밖의 약침 군 11.6%의 차이는 통계적으로 유의하지 않았습니다. 경한 증상은 시술 부위 통증, 붉어짐, 부기, 저림이었고 24시간 안에 좋아졌습니다."]])],
  after=["두 연구 모두 주사 통증의 강도를 따로 재지 않았고, 입원 환자 차트 연구는 기록된 이상반응만 집계해 가벼운 불편이 빠졌을 수 있습니다."],
  srcs=[S_BAE, S_KIM]),
 dict(q="시술 뒤에는 어떤 반응이 생길 수 있나요?",
  paras=["시술 부위의 가려움, 붉어짐, 부기가 흔한 반응이며 대부분은 가볍고 저절로 좋아지지만, 드물게 전신 반응이 생길 수 있어 시술 뒤 상태를 확인하는 것이 중요합니다."],
  bullets=["가벼운 반응: 시술 부위의 가려움, 붉어짐, 부기, 멍(피하 출혈)이 보고되었습니다.",
           "회복 시간: 입원 환자 연구에서 24~552시간 사이에 모두 후유증 없이 회복되었고, 평균은 약 63시간이었습니다.",
           "드문 반응: 같은 연구에서 가슴 불편감과 전신 부종이 각 1명, 중등도 반응은 2명(0.04%)이었고 심한 반응과 아나필락시스는 없었습니다.",
           "시술 부위 반응 외 보고: 설문에서는 두통, 과호흡, 가슴이 답답한 증상 같은 더 불편한 반응도 보고되었습니다."],
  after=["이상반응이 얼마나 자주 생기는지는 연구 방법(차트 기록·설문·무작위시험)에 따라 2%대에서 10%대까지 달라, 하나의 숫자로 단정하기 어렵습니다."],
  srcs=[S_BAE, S_KIM]),
 dict(q="봉침은 알레르기 반응 때문에 위험하지 않나요?",
  paras=["봉독은 알레르기 반응을 일으킬 수 있어 아나필락시스 같은 심한 반응이 드물게 보고되므로, 시술 전 봉독 반응 검사와 시술 뒤 관찰이 필요합니다.",
         "위험을 줄이는 방법이 있어도 위험이 없다는 뜻은 아닙니다."],
  tables=[("봉침 알레르기 반응을 다룬 연구", ["연구", "대상", "결과"], [
      ["Lee 2020", "한 병원에서 봉침을 받은 8,580명, 60,654회", "과민반응은 15명(0.175%), 아나필락시스는 4명(0.047%)이었습니다. 모두 시술 직후부터 1시간 안에 나타났고, 전원 회복했으나 1명은 입원했습니다."],
      ["Park 2015", "145개 연구를 모은 문헌고찰", "무작위시험에서 봉침은 생리식염수 주사보다 이상반응 위험이 3.61배(95% 신뢰구간 2.10~6.20)였고, 자격 없는 시술자에게 받은 뒤 사망한 사례 1건이 보고되었습니다."]])],
  after=["Lee 2020의 저자들은 모든 환자에게 첫 시술 전과 2주 뒤 봉독 반응 검사를 권하면서도, 이 검사로 과민한 환자를 모두 가려내지는 못한다고 밝혔습니다. 15명 중 12명은 여러 번 시술받은 뒤에 반응이 나타났습니다."],
  srcs=[S_LEE, S_PARK]),
 dict(q="지인한의원에서는 봉침을 어떻게 시술하나요?",
  paras=["지인한의원은 시술 전에 증상과 알레르기 병력, 평소 반응을 확인하고 봉독 반응 검사를 한 뒤, 상태에 맞춰 약액의 농도를 정하고 시술 중과 후의 반응을 살핍니다.",
         "봉침은 봉독을 정제한 약액을 아픈 부위나 경혈에 주사기로 주입하는 치료입니다."],
  steps=["어디가 어떻게 아픈지, 알레르기나 과거에 벌에 쏘였을 때의 반응이 있는지, 복용 중인 약이 있는지 여쭙니다.",
         "봉독 반응 검사를 해서 시술이 가능한지 확인합니다.",
         "증상의 정도와 부위, 평소 반응에 맞춰 약액의 농도를 정합니다.",
         "아픈 부위나 경혈에 주입하고, 시술 중 반응을 확인하며 농도를 조절합니다.",
         "시술 뒤 반응을 살피고, 붓기나 가려움이 있으면 알려 주시도록 안내합니다."],
  after=["봉독에 알레르기 반응이 있는 분은 시술이 어려울 수 있어 진료 전에 상담이 필요합니다.",
         "봉침 연구 현황은 고농도봉침 안내 페이지에 정리했습니다."],
  links=[("고농도봉침 안내", "/special/high-dose-bee-venom/")],
  srcs=[]),
 dict(q="봉침 비용은 얼마인가요?",
  paras=["봉침은 건강보험이 적용되지 않는 비급여 치료이고, 비용은 의료기관과 시술 부위, 횟수에 따라 달라 이 글에는 금액을 싣지 않으며 홈페이지 비용안내의 비급여 수가표를 참고하시면 됩니다."],
  bullets=["건강보험 적용 여부: 한국의 연구 논문에서도 약침 치료는 건강보험이 적용되지 않는 것으로 정리되어 있습니다.",
           "금액이 달라지는 요소: 의료기관, 시술 부위의 수, 약액 종류와 농도, 치료 횟수에 따라 달라질 수 있습니다.",
           "진료 전에 여쭤볼 것: 한 번에 드는 비용, 몇 회 치료를 예상하는지, 다른 치료와 함께 하는 경우의 총비용을 확인해 보세요.",
           "비용만 보고 정하지 않기: 시술 전 봉독 반응 검사와 시술 뒤 관찰이 갖춰져 있는지도 함께 살펴보시기 바랍니다."],
  after=["지인한의원은 진찰 뒤 치료 방법과 비용을 설명드리고, 동의하신 뒤에 진행합니다. 구체적인 금액은 홈페이지 비용안내의 비급여 수가표를 참고해 주세요."],
  links=[("비용안내(비급여 수가표)", "/clinic/fees/")],
  srcs=[S_KIM]),
 dict(q="시술 전에 어떤 것을 알려 드리면 좋은가요?",
  paras=["알레르기 병력, 벌에 쏘였을 때의 반응, 복용 중인 약, 이전에 봉침을 맞은 경험과 그때의 반응을 알려 주시면 시술 가능 여부와 농도를 정하는 데 도움이 됩니다."],
  bullets=["알레르기 병력: 약, 음식, 벌레 물림에 대한 반응이 있었는지 알려 주세요.",
           "과거 봉침 경험: 이전에 맞은 곳과 시술 뒤 가려움, 부기, 두드러기가 있었는지 알려 주세요.",
           "복용 중인 약: 병원에서 처방받은 약과 건강기능식품을 함께 알려 주세요.",
           "시술 뒤 대처: 시술 뒤 한 시간 안에 숨이 차거나 온몸에 두드러기가 나거나 어지러우면 바로 알리고, 병원을 떠난 뒤라면 119에 연락하세요."],
  after=["이상반응의 많은 경우가 시술 직후부터 한 시간 안에 나타났다는 보고에 따라 시술 뒤에도 잠시 상태를 살펴보시는 것이 좋습니다."],
  srcs=[S_LEE]),
]

REFS = [
 dict(name="Risk associated with bee venom therapy: a systematic review and meta-analysis", author="Park JH, et al.", journal="PLoS One", year="2015", doi="10.1371/journal.pone.0126971",
  vancouver="Park JH, Yim BK, Lee JH, Lee S, Kim TH. Risk associated with bee venom therapy: a systematic review and meta-analysis. PLoS One. 2015;10(5):e0126971. doi:10.1371/journal.pone.0126971. PMID: 25996493."),
 dict(name="Clinical effectiveness and adverse events of bee venom therapy: a systematic review of randomized controlled trials", author="Jang S, Kim KH", journal="Toxins (Basel)", year="2020", doi="10.3390/toxins12090558",
  vancouver="Jang S, Kim KH. Clinical effectiveness and adverse events of bee venom therapy: a systematic review of randomized controlled trials. Toxins (Basel). 2020;12(9):558. doi:10.3390/toxins12090558."),
 dict(name="Incidence rate of hypersensitivity reactions to bee-venom acupuncture", author="Lee EJ, et al.", journal="Frontiers in Pharmacology", year="2020", doi="10.3389/fphar.2020.545555",
  vancouver="Lee EJ, Ahn YC, Kim YI, Oh MS, Park YC, Son CG. Incidence rate of hypersensitivity reactions to bee-venom acupuncture. Front Pharmacol. 2020;11:545555. doi:10.3389/fphar.2020.545555."),
 dict(name="Characteristics of adverse events in bee venom therapy reported in South Korea: a survey study", author="Kim K, et al.", journal="Toxins (Basel)", year="2021", doi="10.3390/toxins14010018",
  vancouver="Kim K, Jeong H, Lee G, Jang S, Yook T. Characteristics of adverse events in bee venom therapy reported in South Korea: a survey study. Toxins (Basel). 2021;14(1):18. doi:10.3390/toxins14010018. PMID: 35050995."),
 dict(name="Investigation of the adverse events associated with bee venom pharmacopuncture in patients hospitalized in a Korean hospital: a retrospective chart review study", author="Bae IH, et al.", journal="Toxins (Basel)", year="2022", doi="10.3390/toxins14100662",
  vancouver="Bae IH, Jung WS, Kwon S, Lee HG, Cho SY, Park SU, et al. Investigation of the adverse events associated with bee venom pharmacopuncture in patients hospitalized in a Korean hospital: a retrospective chart review study. Toxins (Basel). 2022;14(10):662. doi:10.3390/toxins14100662."),
]

CFG = dict(
 slug="bee-venom-pain-cost", date="2026-12-22", reviewed="2026-12-22", topic="봉침", crumb="봉침 통증·비용",
 title_tag=TITLE + " | 부천 지인한의원 원장 칼럼",
 desc="봉침이 얼마나 아픈지, 시술 뒤 어떤 반응이 생기는지, 알레르기 위험과 비급여 비용은 어떻게 확인하는지 이상반응 연구를 근거로 정리하고 지인한의원의 시술 과정을 설명합니다.",
 h1_plain=TITLE,
 h1_html='봉침은 얼마나 아픈가요?<br><em style="font-style:normal;color:var(--seal)">비용은 얼마인가요?</em><span style="display:block;font-size:14px;font-weight:500;color:var(--ink-soft);margin-top:8px">시술 뒤 반응 연구와 비급여 비용 안내 기준</span>',
 patient_q="봉침은 얼마나 아프고, 비용은 얼마나 드나요?",
 lead="봉침의 통증 정도를 수치로 비교한 연구는 확인하지 못했고, 연구에서는 통증보다 시술 부위의 가려움·붉어짐·부기가 더 자주 보고되었습니다. 비용은 건강보험이 적용되지 않는 비급여라 의료기관마다 달라, 이 글에는 금액을 싣지 않고 진료 때 안내해 드립니다.",
 fig=("/images/column-bee-venom-pain-cost.webp", "부천한의원 봉침", 1200, 800, "※ 이해를 돕기 위한 일러스트입니다."),
 qa=QA,
 summary5=["봉침의 통증 정도를 수치로 비교한 연구는 확인하지 못했고, 느끼는 정도는 사람마다 다릅니다.",
           "시술 뒤에는 시술 부위의 가려움, 붉어짐, 부기가 흔하며 입원 환자 연구에서 모두 후유증 없이 회복되었습니다.",
           "드물게 아나필락시스 같은 심한 알레르기 반응이 보고되어 시술 전 봉독 반응 검사와 시술 뒤 관찰이 필요합니다.",
           "봉침은 건강보험이 적용되지 않는 비급여이며 비용은 의료기관과 시술 조건에 따라 달라 홈페이지 비용안내의 수가표에서 확인하실 수 있습니다.",
           "알레르기 병력, 벌에 쏘였을 때의 반응, 복용 중인 약을 시술 전에 알려 주세요."],
 indiv="알레르기 병력과 시술 부위, 치료 횟수에 따라 반응과 비용이 사람마다 다르니, 진찰을 받으신 뒤 한의사와 상의해 주세요.",
 refs_note="서식은 Vancouver(저자. 제목. 학술지. 연도;권(호):쪽. DOI. PMID)로 통일했습니다. 5편 중 2편이 2021년 이후 문헌이며, 주사 통증의 강도를 직접 측정한 연구는 확인하지 못했습니다.",
 refs=REFS,
 about={"@type": "MedicalTherapy", "name": "봉침(봉독약침)", "alternateName": ["bee venom acupuncture", "bee venom pharmacopuncture", "봉독약침", "봉침 비용", "봉침 통증"]},
 list_title="봉침은 얼마나 아픈가요? 비용은 얼마인가요?",
 list_summary="봉침 뒤 반응과 알레르기 위험을 연구로 정리하고, 비급여 비용을 어떻게 확인하면 좋은지와 지인한의원의 시술 과정을 설명합니다.",
)
if __name__ == "__main__":
    bc.build(CFG)
