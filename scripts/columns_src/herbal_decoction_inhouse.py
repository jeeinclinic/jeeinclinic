# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build_column as bc

TITLE = "보약·한약은 한의원에서 직접 달이나요? — 원내 탕전 기준, 약재 검수, 약탕기 재질·달이는 시간 연구로 본 근거"
S_LAW = ("법제처 법령해석례 26-0409, 의료법 시행규칙 별표 3 탕전실 규정(2026)", "https://www.law.go.kr/LSW/expcInfoP.do?expcSeq=343639")
S_MFDS = ("식약처, 의약품용 한약재의 수입단계 안전관리(식약처스케치 2019.3)", "https://www.mfds.go.kr/webzine/201903/sub06.html")
S_HK = ("홍콩 한의약관리국, 한약 달이기 안내 책자(Preparing Herbal Decoctions)", "https://cmro.gov.hk/html/eng/useful_information/public_health/pamphlet/Preparing_Herbal_Decoctions.html")
S_JEONG = ("Jeong HI 외, 한의원·한방병원 한약 탕전액 중금속·농약 모니터링, IJERPH 2022", "https://doi.org/10.3390/ijerph19148523")
S_SHIN = ("신영 외, 서울지역 유통한약재의 중금속 함량 및 위해성 평가, 분석과학 2023", "https://koreascience.kr/article/JAKO202304657604416.pdf")
S_KIM14 = ("Kim JH 외, 전탕 용기 재질에 따른 탕액 비교, 생약학회지 2014", "https://koreascience.kr/article/JAKO201430754388239.do")
S_KIM12 = ("Kim JH 외, 오적산 가압·비가압 달이는 시간별 비교, J Pharmacopuncture 2012", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4331933")
S_JANG = ("Jang D 외, 팔미지황탕 합탕과 개별 탕의 화학 조성 비교, BMC Complement Med Ther 2025", "https://doi.org/10.1186/s12906-025-05153-w")

QA = [
 dict(q="보약·한약은 한의원에서 직접 달이나요?",
  paras=["한의원은 탕전실을 갖추고 한약을 직접 달일 수 있으며, 지인한의원은 원내에서 옹기 약탕기로 달입니다. 달이는 장소는 한의원마다 달라 물어보셔도 됩니다."],
  bullets=["의료법 시행규칙 별표 3은 탕전실 시설 규격을 두고 있으며, 탕전을 하는 경우에만 탕전실을 갖추도록 되어 있습니다.",
           "같은 별표에서 탕전실은 의료기관이 공동으로 사용할 수 있고, 의료기관에서 분리해 따로 설치할 수도 있다고 정하고 있습니다.",
           "그래서 달이는 장소는 한의원 안일 수도, 공동 또는 별도 탕전실일 수도 있습니다."],
  srcs=[S_LAW]),
 dict(q="한약을 달이기 전에 약재는 어떻게 확인하나요?",
  paras=["수입 한약재는 기원·성상·이물·건조 상태를 보는 관능검사와 중금속·농약 등을 보는 검사를 거쳐 유통되고, 지인한의원은 입고된 약재를 직접 검수한 뒤 사용합니다."],
  bullets=["관능검사(2019년 식약처 안내 기준): 수입 한약재는 식약처 지정 검사기관이 약재의 기원, 성상, 이물, 건조·포장 상태를 종합해 적합 여부를 판단합니다.",
           "위해물질검사: 중금속, 잔류농약, 이산화황, 곰팡이독소 등을 검사합니다.",
           "정밀검사: 대한민국약전 등의 기준에 따라 확인시험, 함량시험, 회분 등을 시험합니다.",
           "2019~2021년 서울에서 유통된 한약재 209품목 4,333건의 납·카드뮴·비소·수은 함량을 조사한 연구에서는 약용 부위에 따라 평균 함량이 달랐고, 납은 부위별 평균 0.123~1.290 mg/kg이었습니다."],
  after=["눈으로 보는 검수는 모양·색·이물·건조 상태를 확인하는 단계이고, 중금속과 농약은 눈으로 알 수 없어 검사기관의 시험 결과에 의존합니다."],
  srcs=[S_MFDS, S_SHIN]),
 dict(q="한의원에서 달인 한약의 중금속·농약을 검사한 연구가 있나요?",
  paras=["2019년 10~12월에 한의원·한방병원·외부 탕전 한약 30건을 검사한 국내 연구가 있으며, 중금속은 모두 연구가 정한 기준 이하였고 유기염소계 농약 5종은 검출되지 않았습니다."],
  bullets=["대상: 자주 쓰는 10개 처방의 탕전액을 한의원, 한방병원, 외부 탕전에서 각 10건씩 모은 30건입니다.",
           "기준: 납 5 ppm, 비소 3 ppm, 카드뮴 0.3 ppm, 수은 0.2 ppm 이하였고 30건 모두 이를 넘지 않았습니다.",
           "농약: 총 DDT, 총 BHC, 알드린, 엔드린, 디엘드린은 어떤 시료에서도 검출되지 않았습니다."],
  after=["이 연구는 표본이 30건으로 적고 중금속과 농약 5종만 검사했으며, 이산화황·곰팡이독소·미생물은 분석하지 않았다고 연구진이 밝혔습니다."],
  srcs=[S_JEONG]),
 dict(q="한약은 약탕기 재질이나 달이는 시간에 따라 달라지나요?",
  paras=["약탕기 재질과 달이는 시간에 따라 우러나는 성분의 양이 달라질 수 있다는 연구가 있지만, 어떤 약탕기가 더 낫다고 정할 근거는 아직 없습니다. 연구마다 한두 가지 처방만 분석했기 때문입니다."],
  bullets=["약탕기 재질: 보중익기탕과 육미지황탕을 유리·옹기·스테인리스 약탕기에서 60·90·120분 달인 국내 연구에서, 보중익기탕의 수율은 재질 간 차이가 없었고 육미지황탕은 90분 이후 유리 약탕기의 수율이 옹기보다 높았습니다. 옹기 약탕기에서는 육미지황탕의 휘발성 성분이 덜 날아가는 결과도 있었으며, 결과는 처방에 따라 달랐습니다.",
           "달이는 시간: 오적산을 60·120·180분 달인 연구에서 비가압 추출의 수율은 60분보다 120분에 42.86%, 180분에 55.31% 높았고, 시간이 길수록 pH는 낮아졌으며 성분별로 늘거나 줄어드는 방향이 달랐습니다. 한 처방을 조건별 3회씩 반복한 연구입니다.",
           "함께 달이기: 팔미지황탕을 여러 약재와 함께 달인 탕액은 약재를 따로 달인 값을 더한 예측과 성분 구성이 달랐습니다(분석한 120개 성분 중 22개). 한 처방에 대한 분석입니다.",
           "홍콩 한의약관리국은 가정에서 달일 때 질그릇·도자기 같은 도기류 용기가 알맞고, 스테인리스를 뺀 금속 용기는 맞지 않는다고 안내합니다."],
  after=["이 연구들은 탕액의 성분량을 분석한 것이어서, 환자에게 어떤 차이가 나타나는지는 보여주지 않습니다."],
  srcs=[S_KIM14, S_KIM12, S_JANG, S_HK]),
 dict(q="한의원에서 달인 한약을 받을 때 무엇을 확인하면 되나요?",
  paras=["어디서 달였는지, 어떤 약재가 들어갔는지, 하루에 몇 번 얼마나 먹는지, 어떻게 보관하는지 네 가지를 받을 때 물어보시면 됩니다."],
  bullets=["달이는 곳: 한의원 안인지, 따로 마련한 탕전실인지 물어보세요.",
           "약재: 처방에 들어간 약재 이름을 알려 달라고 요청하세요. 특히 알레르기가 있거나 다른 약을 드시면 미리 알려 주세요.",
           "복용법: 하루 횟수, 한 번에 먹는 양, 복용 기간을 확인하세요.",
           "보관: 보관 장소와 기간을 확인하고, 복용 중 몸에 맞지 않는 느낌이 들면 한의원에 바로 연락하세요."],
  after=["약재와 달이는 과정이 궁금하시면 진료 때 편하게 물어보셔도 됩니다."]),
 dict(q="지인한의원에서는 한약을 어떻게 달이나요?",
  paras=["지인한의원은 한의사가 진찰해 정한 처방의 약재를 직접 검수한 뒤 원내에서 옹기 약탕기로 달이며, 2026년 12월 기준 누적 한약 처방은 2만 건 이상입니다.",
          "이은혜 대표원장은 2010년 개원 이후 부천 중동에서 16년째 진료하고 있습니다."],
  tables=[("지인한의원 한약 탕전 순서", ["단계", "내용"], [
      ["1. 진찰과 처방 구성", "한의사가 진찰한 뒤 체질과 증상에 맞게 처방을 구성합니다."],
      ["2. 약재 검수", "입고된 약재를 직접 검수한 뒤 사용합니다."],
      ["3. 원내 탕전", "원내에서 옹기 약탕기를 사용해 직접 달입니다."],
      ["4. 복용 안내", "하루 2포 기준으로 복용 기간에 따라 3일분부터 30일분까지 구분해 안내합니다."]])],
  after=["달이는 시간과 처방 구성은 처방에 따라 달라지며, 궁금한 점은 진료 때 설명해 드립니다."],
  fig=("/images/column-herbal-decoction-notice.webp", "부천 한의원 탕전", 1200, 800, "한의원 안에 게시된 원내 탕전 안내 문구")),
]

REFS = [
 dict(name="Monitoring of heavy metals and pesticide residues of herbal decoctions in traditional Korean medicine clinics in Korea", author="Jeong HI, et al.", journal="International Journal of Environmental Research and Public Health", year="2022", doi="10.3390/ijerph19148523",
  vancouver="Jeong HI, Han JE, Shin BC, Jang SB, Won JH, Kim KH, et al. Monitoring of heavy metals and pesticide residues of herbal decoctions in traditional Korean medicine clinics in Korea. Int J Environ Res Public Health. 2022;19(14):8523. doi:10.3390/ijerph19148523."),
 dict(name="Combined decoction selectively modifies chemical composition of traditional Asian medicine: a systematic analysis on Palmijihwang-tang using theoretical additive model", author="Jang D, et al.", journal="BMC Complementary Medicine and Therapies", year="2025", doi="10.1186/s12906-025-05153-w",
  vancouver="Jang D, Shin S, Lee SM, Lee S, Kim CE, Jung J. Combined decoction selectively modifies chemical composition of traditional Asian medicine: a systematic analysis on Palmijihwang-tang using theoretical additive model. BMC Complement Med Ther. 2025;25:417. doi:10.1186/s12906-025-05153-w. PMID: 41204222."),
 dict(name="서울지역 유통한약재의 중금속 함량 및 위해성 평가", author="신영 외", journal="분석과학", year="2023", doi="10.5806/AST.2023.36.6.267",
  vancouver="신영, 박상훈, 한성희, 박소현, 김지혜, 김애경, 외. 서울지역 유통한약재의 중금속 함량 및 위해성 평가. 분석과학. 2023;36(6):267-280. doi:10.5806/AST.2023.36.6.267."),
 dict(name="Compositional differences of Ojeok-san (Wuji-san) decoctions using pressurized or non-pressurized methods for variable extraction times", author="Kim JH, et al.", journal="Journal of Pharmacopuncture", year="2012", doi="10.3831/KPI.2012.15.2.024",
  vancouver="Kim JH, Seo CS, Kim SS, Shin HK. Compositional differences of Ojeok-san (Wuji-san) decoctions using pressurized or non-pressurized methods for variable extraction times. J Pharmacopuncture. 2012;15(2):24-30. doi:10.3831/KPI.2012.15.2.024. PMID: 25780639."),
 dict(name="전탕 용기에 따른 보중익기탕과 육미지황탕 전탕액 비교 연구", author="김정훈 외", journal="생약학회지", year="2014", url="https://koreascience.kr/article/JAKO201430754388239.do",
  vancouver="Kim JH, Lee N, Shin HK, Seo CS. Compositional differences of Bojungikgi-tang and Yukmijihwang-tang decoctions produced by the extractors made of various materials. Kor J Pharmacogn. 2014;45(3):249-255."),
]

CFG = dict(
 slug="herbal-decoction-inhouse", date="2026-12-18", reviewed="2026-12-18", topic="한약탕전", crumb="한약 탕전",
 title_tag=TITLE + " | 부천 지인한의원 원장 칼럼",
 desc="한의원이 한약을 직접 달일 수 있는 근거, 약재 검사 항목, 한의원 탕전액의 중금속·농약 연구(30건), 약탕기 재질·달이는 시간 연구를 정리하고 지인한의원의 원내 탕전 순서를 안내합니다.",
 h1_plain=TITLE,
 h1_html='보약·한약은 한의원에서<br><em style="font-style:normal;color:var(--seal)">직접 달이나요?</em><span style="display:block;font-size:14px;font-weight:500;color:var(--ink-soft);margin-top:8px">원내 탕전 기준, 약재 검수, 약탕기 재질·달이는 시간 연구로 본 근거</span>',
 patient_q="보약이나 한약을 지으면 한의원에서 직접 달여 주나요? 어디서 어떻게 달이는지 궁금합니다.",
 lead="탕전은 한약재를 물에 넣고 끓여 약액을 우려내는 과정입니다. 한의원은 탕전실을 갖추고 한약을 직접 달일 수 있고, 지인한의원은 약재를 직접 검수한 뒤 원내에서 옹기 약탕기로 달입니다. 약재 검사 항목, 한의원 탕전액의 중금속·농약을 조사한 국내 연구, 약탕기 재질과 달이는 시간에 따라 성분량이 달라질 수 있다는 연구를 함께 정리했습니다.",
 fig=("/images/column-herbal-decoction-inhouse.webp", "부천 한의원 탕전", 1200, 800, "지인한의원 원내 탕전 장비"),
 qa=QA,
 summary5=["한약은 한의원 안에서 달이기도 하고 따로 마련한 탕전실에서 달이기도 하니, 어디서 달이는지 물어보셔도 됩니다.",
           "지인한의원은 약재를 직접 검수한 뒤 원내에서 옹기 약탕기로 달이며, 누적 한약 처방은 2만 건 이상입니다.",
           "수입 한약재는 모양·이물 확인과 중금속·농약 검사 같은 기준을 거쳐 유통됩니다.",
           "약탕기 재질과 달이는 시간에 따라 우러나는 성분의 양이 달라질 수 있다는 연구가 있습니다.",
           "받을 때 달인 곳, 들어간 약재, 먹는 방법, 보관 방법을 물어보세요."],
 indiv="달이는 방법과 복용 기간은 처방과 몸 상태에 따라 달라지므로, 궁금한 점은 진료 때 한의사와 상의해 주세요.",
 refs_note="서식은 Vancouver(저자. 제목. 학술지. 연도;권(호):쪽. DOI. PMID)로 통일했습니다. 5편 중 3편이 2021년 이후 문헌이며, 약탕기 재질·달이는 시간 연구는 소수 처방의 성분 분석입니다.",
 refs=REFS,
 about={"@type": "MedicalTherapy", "name": "한약 탕전(달이기)", "alternateName": ["탕전", "한약 달이기", "원내 탕전", "옹기 약탕기", "decoction"]},
 list_title="보약·한약은 한의원에서 직접 달이나요?",
 list_summary="한의원이 한약을 직접 달일 수 있는 근거와 약재 검사 항목, 탕전액 중금속·농약 연구, 약탕기 재질·달이는 시간 연구를 정리하고 지인한의원의 원내 탕전 순서를 안내합니다.",
)
if __name__ == "__main__":
    bc.build(CFG)
