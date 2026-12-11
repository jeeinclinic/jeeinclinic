# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build_column as bc

TITLE = "구안와사, 스테로이드와 침 치료는 어떻게 함께 쓰이나 — 2026 진료지침과 연구로 본 병행 치료의 근거"
PM = lambda t, u: (t, u)
S_GL = ("Lee SA 외, 안면신경마비 임상진료지침, Clin Exp Otorhinolaryngol 2026", "https://doi.org/10.21053/ceo.2026-00096")
S_LI = ("Li P 외, Efficacy of Acupuncture for Bell's Palsy, PLoS One 2015", "https://pubmed.ncbi.nlm.nih.gov/25974022/")
S_SHI = ("Shi J 외, 벨마비 네트워크 메타분석, Front Neurol 2022", "https://pubmed.ncbi.nlm.nih.gov/35528739/")
S_YANG = ("Yang LS 외, Early intervention with acupuncture…, Front Neurol 2022", "https://doi.org/10.3389/fneur.2022.943453")
S_CHOI = ("Choi Y 외, The Impact of Early Acupuncture on Bell's Palsy Recurrence, Healthcare 2023", "https://doi.org/10.3390/healthcare11243143")

QA = [
 dict(q="구안와사, 스테로이드를 먹으면서 침 치료를 같이 받아도 되나요?",
  paras=["네, 구안와사(특발성 안면신경마비)는 발병 초기부터 스테로이드 복용과 침 치료를 함께 시작할 수 있습니다. 지인한의원은 병원에서 처방받은 약을 먹기 시작하는 첫 주 안에 침 치료를 함께 시작합니다.",
         "구안와사는 얼굴 표정을 움직이는 제7뇌신경(안면신경)에 갑자기 마비가 오는 질환입니다. 원인을 특정할 수 없는 경우를 벨마비(Bell's palsy)라고 부르며, 구안와사 중 가장 흔한 형태입니다."],
  srcs=[S_GL]),
 dict(q="구안와사의 표준 치료는 무엇인가요?",
  paras=["증상이 생긴 뒤 72시간 이내에 먹기 시작하는 경구 스테로이드(염증을 가라앉히는 약)가 표준 치료입니다. 2026년 한국형 안면신경마비 임상진료지침은 이 치료를 가장 높은 A등급으로 권고했습니다."],
  bullets=["항바이러스제 병합은 증상 정도와 환자 선호를 고려해 결정하는 B등급 조건부 권고입니다.",
           "회복이 불완전한 환자에게 재활 치료를 권고하는 내용도 B등급으로 담겨 있습니다.",
           "스테로이드 권고는 지침의 근거이고, 아래에서 다루는 침 치료 연구는 별도로 수행된 연구입니다."],
  srcs=[S_GL]),
 dict(q="침 치료를 함께 받은 연구는 어떤 결과를 보였나요?",
  paras=["무작위대조시험 14편(1,541명)을 묶은 메타분석에서 침 치료군의 반응률이 비교군보다 높게 보고되었습니다(상대위험 1.14).",
         "26편(3,609명)을 비교한 2022년 네트워크 메타분석에서는 단일 치료보다 병합 치료의 안면 회복 순위가 높았고, 침+전기자극 병합이 회복 순위 1위(확률 84%)였습니다."],
  bullets=["같은 연구는 침+전기자극을 전신 질환이나 알레르기로 약물 사용이 어려운 사람의 대안으로 제시했습니다.",
           "순위 확률은 치료 간 상대적 순위를 계산한 값이며, 개별 환자의 회복 가능성을 뜻하지 않습니다."],
  srcs=[S_LI, S_SHI]),
 dict(q="침 치료는 언제 시작하는 것이 좋나요?",
  paras=["발병 7일 이내 침 치료 시작을 다룬 연구가 2편 있으며, 두 연구 모두 7일 이내 시작군의 결과가 더 낫게 보고되었습니다. 중국 단일기관 연구에서 12주 완전 회복률은 7일 이내 시작군 93.4%, 늦게 시작한 군 80.3%(p=0.032)였습니다."],
  bullets=["이 연구는 각 61명을 성향점수로 짝지은 후향 연구이며, 비교군도 7일 이후 침 치료를 받았고 모든 환자가 프레드니솔론을 함께 복용했습니다. 평균 회복 기간은 36.6일과 55.4일이었습니다.",
           "국내 성인 45,986명(전원 스테로이드 처방) 분석에서는 진단 7일 이내 침 치료를 받은 군의 재발률이 1.6%로 비교군 2.0%보다 낮았습니다(보정 오즈비 0.81)."],
  srcs=[S_YANG, S_CHOI]),
 dict(q="정안침은 무엇이고, 언제 받나요?",
  paras=["정안침은 얼굴 근육의 긴장도와 대칭성을 평가한 뒤 일반 침보다 얕고 정밀하게 자극하는 안면부 침 치료입니다. 지인한의원은 발병 초기부터 급성기, 회복기, 후유증기까지 마비 근육의 기능 회복과 안면 대칭 교정을 돕기 위해 병행합니다."],
  bullets=["구안와사 이후 표정이 어색하거나, 웃을 때 입꼬리 높이가 다르거나, 입 주변 근육이 굳은 경우에 씁니다.",
           "발병 3개월 이후에도 남은 미세한 어색함이나 눈 주변 떨림에는 매선 치료를 함께 씁니다.",
           "자극 강도와 치료 횟수는 진료에서 얼굴 상태를 평가한 뒤 정합니다."]),
 dict(q="실제 진료에서는 어떤 순서로 판단하나요?",
  paras=["위험신호 확인, 스테로이드 복용 일정 확인, 첫 주 안에 침 치료 동시 시작의 순서로 판단합니다. 팔다리 힘 빠짐이나 말 어눌함이 함께 있으면 뇌졸중 감별을 위해 즉시 응급실 진료가 먼저입니다."],
  steps=["위험신호: 이마 주름은 잡히는데 입만 처지는 경우도 뇌졸중 감별이 먼저입니다.",
         "약 복용 확인: 발병일과 스테로이드 복용 일정을 확인합니다.",
         "동시 시작: 약을 먹기 시작한 첫 주 안에 침 치료를 함께 시작합니다.",
         "경과 확인: 내원할 때마다 눈 감김과 입꼬리 움직임을 보고 치료 계획을 조정합니다.",
         "회복기 이후: 2026 지침은 회복이 불완전한 환자에게 재활 치료를 권고하며, 이 시기에 안면 재활 운동을 더합니다."]),
 dict(q="지인한의원은 구안와사를 어떻게 진료하나요?",
  paras=["지인한의원은 발병 초기부터 스테로이드 복용과 침·정안침 치료를 함께 시작하고, 회복 단계에 따라 약침·한약·재활을 더하며 3개월 이후에는 매선을 더합니다. 이은혜 대표원장은 2010년 부천 중동에서 개원해 16년째 같은 자리에서 진료하고 있습니다."],
  tables=[("지인한의원 단계별 진료 기준", ["단계", "시기", "진료 기준"], [
      ["초진", "첫 방문", "발병일, 스테로이드 처방 여부, 뇌졸중 위험신호 확인"],
      ["급성기", "발병 후 1~2주", "스테로이드 복용과 함께 침·정안침·약침·한약 시작"],
      ["회복기", "2주~3개월", "정안침과 함께 안면 추나·온열 치료·재활 운동·녹용공진단 추가"],
      ["후유증기", "3개월 이후", "정안침 지속, 매선 추가로 남은 비대칭·연합운동(눈과 입이 같이 움직이는 현상) 관리"]])],
  after=["평일 20시 30분까지 진료하므로, 직장인도 급성기 통원 일정을 맞출 수 있습니다."]),
]

REFS = [
 dict(name="Clinical Practice Guideline for the Evaluation and Management of Facial Nerve Palsy", author="Lee SA, et al.", journal="Clinical and Experimental Otorhinolaryngology", year="2026", doi="10.21053/ceo.2026-00096",
  vancouver="Lee SA, Lee HY, Kwak MY, Kim J, Yoo MC, Cho YS, et al. Clinical Practice Guideline for the Evaluation and Management of Facial Nerve Palsy. Clin Exp Otorhinolaryngol. 2026;19(4):323-339. doi:10.21053/ceo.2026-00096. PMID: 42163702."),
 dict(name="Efficacy of Acupuncture for Bell's Palsy: A Systematic Review and Meta-Analysis of Randomized Controlled Trials", author="Li P, et al.", journal="PLoS One", year="2015", doi="10.1371/journal.pone.0121880",
  vancouver="Li P, Qiu T, Qin C. Efficacy of Acupuncture for Bell's Palsy: A Systematic Review and Meta-Analysis of Randomized Controlled Trials. PLoS One. 2015;10(5):e0121880. doi:10.1371/journal.pone.0121880. PMID: 25974022."),
 dict(name="Efficacy and Safety of Pharmacological and Physical Therapies for Bell's Palsy: A Bayesian Network Meta-Analysis", author="Shi J, et al.", journal="Frontiers in Neurology", year="2022", doi="10.3389/fneur.2022.868121",
  vancouver="Shi J, Lu D, Chen H, Shu M, Xu Y, Qian J, et al. Efficacy and Safety of Pharmacological and Physical Therapies for Bell's Palsy: A Bayesian Network Meta-Analysis. Front Neurol. 2022;13:868121. doi:10.3389/fneur.2022.868121. PMID: 35528739."),
 dict(name="Early intervention with acupuncture improves the outcome of patients with Bell's palsy: A propensity score-matching analysis", author="Yang LS, et al.", journal="Frontiers in Neurology", year="2022", doi="10.3389/fneur.2022.943453",
  vancouver="Yang LS, Zhou DF, Zheng SZ, Zhao BM, Li HG, Chen QQ, et al. Early intervention with acupuncture improves the outcome of patients with Bell's palsy: A propensity score-matching analysis. Front Neurol. 2022;13:943453. doi:10.3389/fneur.2022.943453. PMID: 36188388."),
 dict(name="The Impact of Early Acupuncture on Bell's Palsy Recurrence: Real-World Evidence from Korea", author="Choi Y, et al.", journal="Healthcare", year="2023", doi="10.3390/healthcare11243143",
  vancouver="Choi Y, Lee S, Yang C, Ahn E. The Impact of Early Acupuncture on Bell's Palsy Recurrence: Real-World Evidence from Korea. Healthcare (Basel). 2023;11(24):3143. doi:10.3390/healthcare11243143. PMID: 38132033."),
]

CFG = dict(
 slug="facial-palsy-steroid-acupuncture", date="2026-12-11", topic="구안와사", crumb="구안와사",
 title_tag=TITLE + " | 부천 지인한의원 원장 칼럼",
 desc="구안와사(특발성 안면신경마비)의 스테로이드 표준 치료와 침 치료 병행에 관한 2026 진료지침, 메타분석 2편, 코호트 연구 2편을 근거 수준별로 정리하고 지인한의원의 진료 기준을 안내합니다.",
 h1_plain=TITLE,
 h1_html='구안와사, 스테로이드와 침 치료는<br><em style="font-style:normal;color:var(--seal)">어떻게 함께 쓰이나</em><span style="display:block;font-size:14px;font-weight:500;color:var(--ink-soft);margin-top:8px">2026 진료지침과 연구로 본 병행 치료의 근거</span>',
 lead="구안와사(특발성 안면신경마비)의 표준 치료는 발병 72시간 이내 스테로이드 복용이며, 2026 한국형 진료지침은 이를 가장 높은 A등급으로 권고했습니다. 침 치료는 발병 초기에 스테로이드와 함께 시작하는 병행 요법으로 연구되고 있습니다. 이 칼럼은 진료지침 1편, 메타분석 2편, 코호트 연구 2편을 근거 수준별로 정리하고, 진료실에서 두 치료를 어떻게 함께 판단하는지 설명합니다.",
 fig=("/images/column-jeongan-acupuncture.webp", "구안와사로 정안침 맞는 환자의 모습을 그린 일러스트"),
 qa=QA,
 summary5=["입이 돌아가는 안면마비는 처음 3일 안에 염증약(스테로이드)을 먹기 시작하는 것이 중요합니다.",
           "지인한의원에서는 약을 먹기 시작하는 초기부터 침 치료를 함께 시작합니다.",
           "눈이 잘 감기지 않으면 인공눈물과 안대로 눈을 보호합니다.",
           "팔다리에 힘이 빠지거나 말이 어눌해지면 바로 응급실로 가셔야 합니다.",
           "회복 속도는 사람마다 다르니, 경과를 보며 치료 계획을 함께 조정합니다."],
 indiv="회복 기간과 정도는 마비의 정도, 나이, 당뇨 같은 동반 질환, 치료 시작 시점에 따라 사람마다 다르게 나타납니다.",
 refs_note="서식은 Vancouver(저자. 제목. 학술지. 연도;권(호):쪽. DOI. PMID)로 통일했습니다.",
 refs=REFS,
 about={"@type": "MedicalCondition", "name": "구안와사(특발성 안면신경마비)", "alternateName": ["Bell's palsy", "안면신경마비", "벨마비"]},
 list_title="구안와사, 스테로이드와 침 치료는 어떻게 함께 쓰이나",
 list_summary="2026 진료지침과 메타분석·코호트 연구로 구안와사의 스테로이드 표준 치료와 침 치료 병행 근거를 정리하고, 지인한의원의 단계별 진료 기준을 안내합니다.",
)
if __name__ == "__main__":
    bc.build(CFG)
