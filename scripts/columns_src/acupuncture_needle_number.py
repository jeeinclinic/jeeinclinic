# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build_column as bc

TITLE = "침치료 갯수가 많다고 치료 효과가 더 좋을까? — 침 개수 연구와 침 구성 방식으로 본 근거"
S_MAC = ("MacPherson H 외, 침 치료 특성과 결과의 관계 개별환자자료 메타분석, PLoS One 2013", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3795671")
S_CEC = ("Ceccherelli F 외, 침 3·5·11개 비교 무작위 시험, Acupunct Electrother Res 2014", "https://pubmed.ncbi.nlm.nih.gov/25693307/")
S_YOON = ("Yoon DE 외, 수침 용량 요소와 용량-반응 관계 체계적 문헌고찰, Am J Chin Med 2022", "https://pubmed.ncbi.nlm.nih.gov/35300569/")
S_FEI = ("Fei YT 외, 침 무작위 시험 설계의 방법론적 과제, BMJ 2022", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8868049")
S_XIONG = ("Xiong J 외, 근막통증증후군 침치료 체계적 문헌고찰·메타분석, Front Neurol 2024", "https://pubmed.ncbi.nlm.nih.gov/38765261/")
S_PARK = ("Park M, Kim S, 전통 한국 사암침의 현대 임상적 접근, Evid Based Complement Alternat Med 2015", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4619944")

QA = [
 dict(q="침 개수는 왜 아픈 부위나 올 때마다 다른가요?",
  paras=["침 개수는 정해 둔 숫자가 아니라 그날 진찰로 정한 치료 구성의 결과이며, 아픈 부위와 범위, 근육이 뭉친 곳의 수에 따라 매번 달라질 수 있습니다.",
         "지인한의원은 사암침, 주행침, 체침, 아시혈 침을 함께 쓰고 근육의 경결점(트리거 포인트)에는 TP 요법을 더하기도 해서, 같은 증상이어도 침 구성이 달라집니다."],
  bullets=["아픈 부위: 목, 허리, 무릎처럼 부위가 다르면 지나가는 경락과 근육이 달라 침 놓는 자리가 달라집니다.",
           "증상의 범위: 한 곳만 아픈지 여러 곳이 함께 아픈지에 따라 침 놓는 곳이 늘거나 줄어듭니다.",
           "그날의 상태: 지난 치료 뒤 통증이 어떻게 변했는지, 눌렀을 때 아픈 곳이 옮겨졌는지에 따라 구성을 조정합니다.",
           "경결점의 유무: 근육에 뭉친 곳이 있는지, 몇 곳인지에 따라 TP 요법을 더하기도 합니다."]),
 dict(q="지인한의원에서 쓰는 침 방식은 서로 어떻게 다른가요?",
  paras=["지인한의원은 사암침, 주행침, 체침, 아시혈 침을 필요에 맞게 섞어 쓰고, 방식마다 침 놓는 위치를 정하는 기준이 달라 침 개수도 달라집니다."],
  tables=[("침 방식별 위치 기준과 침 개수가 달라지는 이유", ["방식", "침 놓는 위치 기준", "침 개수가 달라지는 이유"], [
      ["사암침", "한국에서 전해 온 침법으로, 오수혈을 조합해 보사(보태고 덜어 냄)하는 원리를 씁니다.", "선택한 오수혈 조합에 따라 달라집니다."],
      ["주행침", "경락의 주행방향에 따라 놓는 침입니다.", "경락이 지나가는 범위에 따라 달라집니다."],
      ["체침", "몸통과 팔다리의 경혈에 놓는 일반적인 침입니다.", "증상 부위와 범위에 따라 달라집니다."],
      ["아시혈 침", "눌렀을 때 아프거나 불편한 곳에 놓습니다.", "아픈 곳의 수와 넓이에 따라 달라집니다."],
      ["TP 요법", "근육에서 단단하게 뭉친 경결점(트리거 포인트)에 시행합니다.", "뭉친 곳의 수와 위치에 따라 달라집니다."]])],
  after=["한 번의 치료에 여러 방식을 섞기 때문에, 방식별 침 개수를 더한 값이 그날의 침 개수가 됩니다."],
  srcs=[S_PARK]),
 dict(q="침치료 갯수가 많다고 치료 효과가 더 좋을까요?",
  paras=["침 개수가 많을수록 효과가 더 커진다고 단정할 근거는 부족하고, 연구에 따라 결과가 엇갈리며 자극 강도 같은 다른 요소도 함께 살펴야 합니다."],
  tables=[("침 개수와 효과를 다룬 연구", ["연구", "대상", "침 개수와 관련된 결과"], [
      ["MacPherson 2013", "만성 통증 29개 시험, 17,922명", "가짜침과 비교하면 침 개수에 따른 효과 차이를 보여 주는 근거가 거의 없었습니다. 무치료와 비교하면 침이 많을수록 효과가 컸다는 결과(침 5개당 0.33 표준편차)가 있으나, 저자들은 소수 시험에 근거한 우연일 수 있는 추정치라고 밝혔습니다."],
      ["Ceccherelli 2014", "경부 근막통증 90명", "침 11개, 5개, 3개를 각 30명에게 놓았더니 세 군 모두 통증이 유의하게 줄었고, 군 사이에 임상적으로 의미 있는 차이가 없었습니다."],
      ["Yoon 2022", "용량을 비교한 14개 연구", "침 개수를 달리한 연구 7개 중 2개에서만 높은 용량 군의 반응이 유의하게 컸습니다. 자극 강도는 6개 중 4개, 치료 횟수·빈도는 3개 중 0개였습니다."]])],
  after=["2022년 문헌고찰은 자극 강도가 임상 반응에 큰 영향을 줄 수 있다고 밝혔습니다. 침 개수는 효과를 보장하는 숫자가 아닙니다."],
  srcs=[S_MAC, S_CEC, S_YOON]),
 dict(q="올 때마다 침이 달라지면 치료가 일정하지 않은 건가요?",
  paras=["같은 진단이어도 사람과 날에 따라 침 구성을 달리하는 것은 한의 침치료의 일반적인 방식이며, 처방을 고정한 경우와 맞춤 처방한 경우의 통증 완화 차이가 크지 않았다는 분석도 있습니다."],
  bullets=["맞춤 치료: 한의 침치료에서는 증상 양상과 경락, 체질에 맞춰 치료를 정해서, 같은 서양의학 진단이라도 침 구성이 달라질 수 있다고 정리되어 있습니다.",
           "처방 방식 비교: 만성 통증 개별환자자료 분석에서 고정·유연·맞춤 처방 사이에 통증 완화의 유의한 차이는 없었습니다.",
           "치료 횟수: 같은 분석에서 통증 완화는 침 개수가 아니라 치료 횟수와 연관이 있었습니다.",
           "근막통증 연구: 근막통증증후군 10개 시험(852명)의 메타분석에서 통증이 줄었으나 시험 사이의 차이가 매우 컸고, 저자들은 알맞은 혈자리와 치료 시간을 더 연구해야 한다고 밝혔습니다."],
  srcs=[S_FEI, S_XIONG]),
 dict(q="지인한의원에서는 침을 어떻게 구성하나요?",
  paras=["지인한의원은 매번 진찰로 아픈 부위와 뭉친 곳을 확인한 뒤 사암침, 주행침, 체침, 아시혈 침, TP 요법 중 필요한 방식을 골라 구성합니다.",
         "이은혜 대표원장은 2010년 개원 이후 부천 중동에서 16년째 진료하고 있습니다."],
  steps=["어디가 어떻게 아픈지, 언제 심해지는지 여쭙고 아픈 곳을 눌러 확인합니다.",
         "아픈 부위와 연결된 경락을 확인해 경락의 주행방향에 따라 침 놓을 자리를 정합니다.",
         "필요하면 사암침으로 손발의 경혈을 더하고, 몸의 경혈에는 체침을 놓습니다.",
         "눌렀을 때 아픈 아시혈과 근육이 뭉친 경결점을 찾아 필요한 곳에 침 또는 TP 요법을 더합니다.",
         "치료 뒤 반응을 확인하고, 다음 치료에서 구성을 조정합니다."],
  after=["같은 증상으로 오셔도 그날 확인된 상태가 다르면 침 구성이 달라질 수 있습니다."]),
 dict(q="침 맞을 때 무엇을 알려 드리면 도움이 되나요?",
  paras=["지난 치료 뒤 통증의 변화, 아픈 시간대와 동작, 복용 중인 약, 침 놓은 뒤 남은 불편을 알려 주시면 그날의 침 구성을 정하는 데 도움이 됩니다."],
  bullets=["통증의 변화: 좋아진 곳, 그대로인 곳, 새로 아픈 곳을 구분해 말씀해 주세요.",
           "통증이 심해지는 때: 아침, 저녁, 특정 동작 같은 상황을 알려 주세요.",
           "복용 중인 약: 혈액을 묽게 하는 약을 드시면 미리 알려 주세요.",
           "침 놓은 뒤 불편: 침 놓은 자리의 통증이나 멍이 남으면 다음 진료 때 말씀해 주세요."],
  after=["침 개수나 침 방식이 궁금하시면 진료 때 편하게 물어보셔도 됩니다."]),
]

REFS = [
 dict(name="Characteristics of acupuncture treatment associated with outcome: an individual patient meta-analysis of 17,922 patients with chronic pain in randomised controlled trials", author="MacPherson H, et al.", journal="PLoS One", year="2013", doi="10.1371/journal.pone.0077438",
  vancouver="MacPherson H, Maschino AC, Lewith G, Foster NE, Witt C, Vickers AJ; Acupuncture Trialists' Collaboration. Characteristics of acupuncture treatment associated with outcome: an individual patient meta-analysis of 17,922 patients with chronic pain in randomised controlled trials. PLoS One. 2013;8(10):e77438. doi:10.1371/journal.pone.0077438. PMID: 24146995."),
 dict(name="3,5,11 needles: looking for the perfect number of needles--a randomized and controlled study", author="Ceccherelli F, et al.", journal="Acupuncture & Electro-Therapeutics Research", year="2014", doi="10.3727/036012914X14109544776097",
  vancouver="Ceccherelli F, Marino E, Caliendo A, Dezzoni R, Roveri A, Gagliardi G. 3,5,11 needles: looking for the perfect number of needles--a randomized and controlled study. Acupunct Electrother Res. 2014;39(3-4):241-258. doi:10.3727/036012914X14109544776097. PMID: 25693307."),
 dict(name="Identifying dose components of manual acupuncture to determine the dose-response relationship of acupuncture treatment: a systematic review", author="Yoon DE, et al.", journal="The American Journal of Chinese Medicine", year="2022", doi="10.1142/S0192415X22500264",
  vancouver="Yoon DE, et al. Identifying dose components of manual acupuncture to determine the dose-response relationship of acupuncture treatment: a systematic review. Am J Chin Med. 2022;50(3):653-671. doi:10.1142/S0192415X22500264. PMID: 35300569."),
 dict(name="Methodological challenges in design and conduct of randomised controlled trials in acupuncture", author="Fei YT, et al.", journal="BMJ", year="2022", doi="10.1136/bmj-2021-064345",
  vancouver="Fei YT, Cao HJ, Xia RY, Chai QY, Liang CH, Feng YT, et al. Methodological challenges in design and conduct of randomised controlled trials in acupuncture. BMJ. 2022;376:e064345. doi:10.1136/bmj-2021-064345. PMID: 35217507."),
 dict(name="Acupuncture therapy on myofascial pain syndrome: a systematic review and meta-analysis", author="Xiong J, et al.", journal="Frontiers in Neurology", year="2024", doi="10.3389/fneur.2024.1374542",
  vancouver="Xiong J, Zhou X, Luo X, Gong X, Jiang L, Luo Q, et al. Acupuncture therapy on myofascial pain syndrome: a systematic review and meta-analysis. Front Neurol. 2024;15:1374542. doi:10.3389/fneur.2024.1374542. PMID: 38765261."),
 dict(name="A modern clinical approach of the traditional Korean Saam acupuncture", author="Park M, Kim S", journal="Evidence-Based Complementary and Alternative Medicine", year="2015", doi="10.1155/2015/703439",
  vancouver="Park M, Kim S. A modern clinical approach of the traditional Korean Saam acupuncture. Evid Based Complement Alternat Med. 2015;2015:703439. doi:10.1155/2015/703439. PMID: 26539231."),
]

CFG = dict(
 slug="acupuncture-needle-number", date="2026-12-21", reviewed="2026-12-21", topic="침치료", crumb="침 개수",
 title_tag=TITLE + " | 부천 지인한의원 원장 칼럼",
 desc="침치료 개수가 많다고 효과가 더 좋은지 연구로 정리하고, 침 개수가 아픈 부위나 올 때마다 달라지는 이유를 사암침·주행침·체침·아시혈·TP 요법의 위치 기준으로 설명합니다.",
 h1_plain=TITLE,
 h1_html='침치료 갯수가 많다고<br><em style="font-style:normal;color:var(--seal)">치료 효과가 더 좋을까?</em><span style="display:block;font-size:14px;font-weight:500;color:var(--ink-soft);margin-top:8px">침 개수 연구와 침 구성 방식으로 본 근거</span>',
 patient_q="침 개수가 아픈 부위나 올 때마다 다른데, 침이 많다고 치료 효과가 더 좋은가요?",
 lead="침 개수가 많다고 치료 효과가 더 커진다고 단정할 근거는 부족합니다. 침 개수는 정해 둔 숫자가 아니라 그날 진찰로 정한 치료 구성의 결과이며, 지인한의원은 사암침, 주행침, 체침, 아시혈 침을 쓰고 경결점에는 TP 요법을 더하기도 해서 매번 달라질 수 있습니다.",
 fig=("/images/column-acupuncture-needle-number.webp", "부천한의원 침 갯수", 1200, 800, "※ 이해를 돕기 위한 이미지입니다."),
 qa=[QA[2], QA[0], QA[1], QA[3], QA[4], QA[5]],
 summary5=["침 개수가 많다고 치료 효과가 더 커진다고 단정할 근거는 부족합니다.",
           "아픈 부위, 증상의 범위, 그날의 상태, 근육이 뭉친 곳의 수에 따라 침 개수가 달라집니다.",
           "지인한의원은 사암침, 주행침, 체침, 아시혈 침을 쓰고 경결점에는 TP 요법을 더하기도 합니다.",
           "침 3·5·11개를 비교한 시험에서도 세 군의 통증 감소에 임상적으로 의미 있는 차이가 없었습니다.",
           "지난 치료 뒤 통증의 변화와 복용 중인 약을 알려 주시면 침 구성을 정하는 데 도움이 됩니다."],
 indiv="아픈 부위와 원인, 통증의 기간, 복용 중인 약에 따라 침 구성과 반응이 사람마다 다르니, 진찰을 받으신 뒤 한의사와 상의해 주세요.",
 refs_note="서식은 Vancouver(저자. 제목. 학술지. 연도;권(호):쪽. DOI. PMID)로 통일했습니다. 6편 중 3편이 2021년 이후 문헌이며, 침 개수를 직접 비교한 연구는 대부분 근막통증·만성 통증 대상입니다.",
 refs=REFS,
 about={"@type": "MedicalTherapy", "name": "침 치료(침구 치료)", "alternateName": ["acupuncture", "침 개수", "사암침", "주행침", "체침", "아시혈", "TP 요법", "트리거 포인트"]},
 list_title="침치료 갯수가 많다고 치료 효과가 더 좋을까?",
 list_summary="침 개수와 효과를 다룬 연구를 정리하고, 침 개수가 달라지는 이유를 사암침·주행침·체침·아시혈·TP 요법의 위치 기준으로 설명합니다.",
)
if __name__ == "__main__":
    bc.build(CFG)
