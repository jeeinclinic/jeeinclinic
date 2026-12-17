# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build_column as bc

TITLE = "다이어트 한약에 쓰는 마황, 안전할까요? — 체중 감량 시험·이상반응·안전 사용 기준으로 본 근거"
S_SHE = ("Shekelle PG 외, 에페드라·에페드린 체중 감량 메타분석, JAMA 2003", "https://pubmed.ncbi.nlm.nih.gov/12672771/")
S_SONG = ("송미영 외, 비만처방에서의 안전한 마황 사용 지침, 대한한방비만학회지 2006", "https://koreascience.or.kr/article/JAKO200624766013941.pdf")
S_JO = ("조가원 외, 비만 치료에서 마황 및 에페드린의 유효성·안전성 RCT 고찰, 대한한의학회지 2017", "https://www.koreascience.or.kr/article/JAKO201734158661255.pdf")
S_YOO = ("Yoo HJ 외, 에페드린 함유 제품 체중·지질 메타분석, Pharmaceuticals 2021", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8618781")
S_CHO21 = ("조민 외, 비만 치료 연구에서 마황의 안전성 분석, 한방비만학회지 2021", "https://koreascience.kr/article/JAKO202107547748339.pdf")
S_CHO24 = ("Cho H 외, 마황 함유 경구약 체중 감량 체계적 문헌고찰, Front Pharmacol 2024", "https://doi.org/10.3389/fphar.2024.1397247")
S_PDR = ("PDR 약물 정보, 교감신경작용제와 혈당 상승(당뇨약 상호작용)", "https://www.pdr.net/drug-summary/Akovaz-ephedrine-sulfate-23927")
S_FDA = ("FDA, 에페드린 알칼로이드 함유 건강보조식품 판매 금지 최종 규칙(2004)", "https://www.govinfo.gov/content/pkg/FR-2004-02-11/html/04-2912.htm")
S_MFDS = ("식약처 의약품 안전사용 매뉴얼(경구 혈당강하제) 개정 보도", "https://www.dailypharm.com/user/news/135608")

QA = [
 dict(q="다이어트 한약에 쓰는 마황, 안전한가요?",
  paras=["마황은 건강한 성인에게 정해진 용량 안에서 쓴 시험에서 중대한 이상반응이 보고되지 않았지만, 안전이 보장된다고 말할 수는 없습니다. 두근거림, 불면, 두통이 흔하고, 맥박이 빨라지므로 대상과 용량을 가려서 써야 합니다."],
  bullets=["마황의 주성분 에페드린은 교감신경을 자극해 식욕을 줄이고 열 생산을 높이는 작용 때문에 비만 처방에 쓰였습니다.",
           "체중 감량 시험의 이상반응은 대부분 가벼웠지만, 시험은 규모가 작고 6~9개월 이내였습니다.",
           "심장질환, 고혈압, 갑상선질환, 당뇨병이 있거나 해당 약을 복용 중인 분은 국내 지침에서 금기 대상으로 분류합니다."],
  srcs=[S_CHO21, S_JO, S_SONG]),
 dict(q="마황 다이어트 한약은 체중을 얼마나 줄인다고 보고되었나요?",
  paras=["에페드린 함유 제품은 위약보다 체중이 평균 약 2 kg 더 줄었다는 메타분석이 있습니다. 체중이 줄었다는 보고는 있지만 폭이 크지 않고, 장기 자료는 부족합니다."],
  tables=[("마황·에페드린 체중 감량 연구 요약", ["연구", "분석 규모", "보고된 결과"], [
      ["Shekelle 2003 (JAMA)", "무작위 대조시험과 증례 보고", "단기간 월 평균 약 0.9 kg 더 감소. 6개월을 넘는 시험은 없음"],
      ["Yoo 2021 (Pharmaceuticals)", "체중 분석 9개 연구, 534명", "위약 대비 평균 1.97 kg 더 감소(95% 신뢰구간 1.57~2.38 kg)"],
      ["Cho 2024 (Front Pharmacol)", "16개 시험, 1,460명", "체중·허리둘레 감소, 이상반응 위험은 대조군과 차이 없음(상대위험 0.99). 모든 시험에 편향 위험 우려가 있었음"]])],
  after=["연구 대부분은 카페인 등 다른 성분과 함께 쓴 제품이고, 시험 규모는 40~80명으로 작았습니다."],
  srcs=[S_SHE, S_YOO, S_CHO24, S_CHO21]),
 dict(q="마황을 먹으면 어떤 이상반응이 보고되었나요?",
  paras=["마황 시험에서 가장 흔한 이상반응은 두통, 두근거림, 입마름, 불면이었고, 맥박이 빨라지는 경향이 확인되었습니다. 심박수는 위약보다 평균 분당 5.76회 높았습니다."],
  bullets=["16개 시험 분석: 두통이 가장 많았고 두근거림, 식욕 감소, 입마름, 설사, 소화불량, 메스꺼움·구토, 변비, 가슴 쓰림이 뒤를 이었습니다.",
           "심박수: 4개 연구 분석에서 분당 5.76회 증가(95% 신뢰구간 3.42~8.10). 혈압은 전체적으로 뚜렷한 차이가 없었습니다.",
           "마황 시험 6개를 분석한 국내 연구에서는 중대한 이상반응이 보고되지 않았고, 연구진은 이미 맥박이 빠른 분은 주의하고 정기적으로 확인하라고 권했습니다.",
           "에페드라·에페드린 시험 50개의 안전성 분석에서 정신·자율신경·위장관 증상과 두근거림의 오즈(발생 가능성)가 2.2~3.6배 높았습니다."],
  srcs=[S_CHO24, S_YOO, S_CHO21, S_SHE]),
 dict(q="미국에서는 마황 제품을 금지했는데, 한약 마황도 같은 위험이 있나요?",
  paras=["미국 FDA는 2004년 에페드린 알칼로이드가 든 건강보조식품을 심근경색·뇌졸중 위험을 이유로 금지했습니다. 마황의 성분이 같으므로, 한약에서도 용량과 대상 관리가 중요하다는 것이 국내 문헌의 입장입니다."],
  bullets=["금지 대상은 건강보조식품이며, 정해진 용량 없이 카페인과 함께 팔리던 제품이 문제가 되었습니다.",
           "국내 한의 연구진은 FDA 결정 이후 마황 사용을 줄이는 대신, 개량된 마황 사용 지침을 만들어야 한다고 제안했습니다.",
           "한약은 한의사가 진찰한 뒤 용량을 정해 처방한다는 점에서 구조가 다르지만, 같은 성분이므로 병력·복용 약 확인이 필수입니다."],
  srcs=[S_FDA, S_JO, S_SONG]),
 dict(q="마황을 쓸 때 보고된 안전 사용 기준은 무엇인가요?",
  paras=["국내 지침은 마황을 건강한 성인에게 하루 4.5~7.5 g(에페드린 약 90~150 mg) 이내로 최대 6개월까지 쓰고, 복용 2~3일과 2주 뒤에 확인하도록 제안했습니다."],
  tables=[("마황 비만 치료 안전 사용 기준(국내 연구 제안)", ["항목", "내용"], [
      ["하루 용량", "마황 4.5~7.5 g(에페드린 약 90~150 mg). 미국 FDA 상한 150 mg/일, 독일 상한 120 mg/일이 연구에서 기준으로 인용됨"],
      ["사용 기간", "최대 6개월"],
      ["대상", "일반적으로 건강한 성인"],
      ["금기·주의", "임신·수유, 심장질환, 갑상선질환, 당뇨병, 고혈압, 정신질환, 녹내장, 배뇨장애, 전립선비대, MAO 억제제 등 복용"],
      ["점검 시점", "복용 2~3일 뒤와 2주 뒤 혈압·맥박·증상 확인"]])],
  after=["이 기준은 2006년 제안과 2017년 문헌 고찰이며, 카페인이 든 제품이나 다른 교감신경 자극 약과 함께 쓸 때는 맥박과 혈압이 더 오를 수 있어 미리 확인해야 합니다."],
  srcs=[S_SONG, S_JO, S_CHO21]),
 dict(q="마황이 든 다이어트 한약을 먹기 전에 무엇을 확인해야 하나요?",
  paras=["처방에 마황이 들어 있는지, 하루 용량이 얼마인지, 심장·혈압·갑상선·당뇨 같은 병력과 복용 약을 한의원이 확인했는지 먼저 보시기 바랍니다."],
  bullets=["병력과 복용 약: 고혈압약, 당뇨약, 감기약, 카페인이 든 건강식품까지 모두 알려 주세요. 슈도에페드린 성분 감기약은 마황과 같은 계열의 작용을 합니다.",
           "기준 수치: 복용 전 혈압과 맥박을 재 두면 변화를 비교하기 쉽습니다.",
           "복용 중: 맥박이 빨라지거나 잠들기 어려우면 용량 조절을 상의하세요.",
           "중단 신호: 심한 두근거림, 가슴 통증, 심한 어지러움, 두통이 계속되면 복용을 멈추고 바로 상담하세요."],
  srcs=[S_SONG, S_CHO21]),
 dict(q="지인한의원에서는 마황이 든 다이어트 한약을 어떻게 처방하나요?",
  paras=["이은혜 대표원장은 마황이 포함되는 처방일 때 병력과 복용 약, 혈압·맥박을 확인한 뒤 용량을 정하고, 해당 질환이 있는 분에게는 마황이 없는 구성을 우선 고려합니다. 지인한의원은 2010년 개원 이후 환자의 복용 약과 건강 상태를 먼저 확인해 왔습니다."],
  tables=[("지인한의원 다이어트 한약 진료 순서", ["단계", "내용"], [
      ["1. 병력·복용 약 확인", "심장질환, 고혈압, 갑상선질환, 당뇨병 여부와 복용 중인 약을 확인합니다."],
      ["2. 혈압·맥박 측정", "처방 전 기준 수치를 확인합니다."],
      ["3. 처방 구성 결정", "마황 포함 여부와 하루 용량을 정하고, 금기에 해당하면 마황 없는 구성을 고려합니다."],
      ["4. 복용 후 점검", "복용 2~3일 뒤와 2주 뒤 증상과 맥박을 확인하며 조정합니다."]])],
  after=["체중 감량 속도와 처방 구성은 체질과 건강 상태에 따라 달라지므로 진찰 후에 정합니다."]),
]

REFS = [
 dict(name="Efficacy and safety of ephedra and ephedrine for weight loss and athletic performance: a meta-analysis", author="Shekelle PG, et al.", journal="JAMA", year="2003", doi="10.1001/jama.289.12.1537",
  vancouver="Shekelle PG, Hardy ML, Morton SC, Maglione M, Mojica WA, Suttorp MJ, et al. Efficacy and safety of ephedra and ephedrine for weight loss and athletic performance: a meta-analysis. JAMA. 2003;289(12):1537-1545. doi:10.1001/jama.289.12.1537. PMID: 12672771."),
 dict(name="비만처방에서의 안전한 마황 사용 지침 (The safety guidelines for use of Ma-huang in obesity treatment)", author="송미영 외", journal="대한한방비만학회지", year="2006", url="https://koreascience.or.kr/article/JAKO200624766013941.pdf",
  vancouver="Song MY, Kim HJ, Lee MJ. The safety guidelines for use of Ma-huang in obesity treatment. J Korean Oriental Assoc Study Obes. 2006;6(2):17-27."),
 dict(name="비만 치료에서 마황 및 에페드린의 유효성, 안전성에 대한 고찰: RCT 연구를 중심으로", author="조가원 외", journal="대한한의학회지", year="2017", doi="10.13048/jkm.17034170",
  vancouver="Jo GW, Ok JM, Kim SY, Lim YW. Review on the efficacy and safety of mahuang and ephedrine in the treatment of obesity: focused on RCT. J Korean Med. 2017;38(3):170-184. doi:10.13048/jkm.17034170."),
 dict(name="Effects of ephedrine-containing products on weight loss and lipid profiles: a systematic review and meta-analysis of randomized controlled trials", author="Yoo HJ, et al.", journal="Pharmaceuticals (Basel)", year="2021", doi="10.3390/ph14111198",
  vancouver="Yoo HJ, Yoon HY, Yee J, Gwak HS. Effects of ephedrine-containing products on weight loss and lipid profiles: a systematic review and meta-analysis of randomized controlled trials. Pharmaceuticals (Basel). 2021;14(11):1198. doi:10.3390/ph14111198. PMID: 34832979."),
 dict(name="비만 치료 연구에서 마황의 안전성 분석", author="조민 외", journal="한방비만학회지", year="2021", doi="10.15429/jkomor.2021.21.2.95",
  vancouver="Cho M, Kim S, Kim H, Song MY. Analysis of safety of mahuang in studies for treatment of obesity. J Korean Med Obes Res. 2021;21(2):95-104. doi:10.15429/jkomor.2021.21.2.95."),
 dict(name="Efficacy and safety of ephedra-containing oral medications: a systematic review, meta-analysis, and exploratory dose-response analysis for weight reduction", author="Cho H, et al.", journal="Frontiers in Pharmacology", year="2024", doi="10.3389/fphar.2024.1397247",
  vancouver="Cho H, Oh J, Chu H, Jin H, Leem J. Efficacy and safety of ephedra-containing oral medications: a systematic review, meta-analysis, and exploratory dose-response analysis for weight reduction. Front Pharmacol. 2024;15:1397247. doi:10.3389/fphar.2024.1397247."),
]

CFG = dict(
 slug="ephedra-diet-safety", date="2026-12-17", reviewed="2026-12-17", topic="마황", crumb="마황",
 title_tag=TITLE + " | 부천 지인한의원 원장 칼럼",
 desc="다이어트 한약에 쓰는 마황의 체중 감량 폭(위약 대비 약 2 kg), 이상반응(심박수 분당 5.76회 증가), 국내 안전 사용 기준(하루 4.5~7.5 g, 최대 6개월)을 메타분석으로 정리하고 복용 전 확인할 점을 안내합니다.",
 h1_plain=TITLE,
 h1_html='다이어트 한약에 쓰는 마황, 안전할까요?<span style="display:block;font-size:14px;font-weight:500;color:var(--ink-soft);margin-top:8px">체중 감량 시험·이상반응·안전 사용 기준으로 본 근거</span>',
 patient_q="다이어트 한약에 마황이 들어간다는데, 먹어도 안전한가요?",
 lead="마황의 체중 감량 시험에서 위약보다 평균 약 2 kg 더 줄었다는 보고가 있고, 건강한 성인 시험에서 중대한 이상반응은 보고되지 않았습니다. 다만 두근거림과 불면이 흔하고 맥박이 분당 약 6회 빨라져, 심장질환·고혈압·갑상선질환·당뇨병이 있는 분은 국내 지침에서 금기로 봅니다. 용량과 병력 확인이 필수입니다.",
 fig=("/images/column-ephedra-diet-safety.webp", "다이어트 한약", 1200, 800, "※ 이해를 돕기 위한 일러스트입니다."),
 qa=QA,
 summary5=["마황은 체중을 위약보다 평균 약 2 kg 더 줄였다는 보고가 있으나 폭이 크지 않습니다.",
           "흔한 이상반응은 두통, 두근거림, 입마름, 불면이며 맥박이 분당 약 6회 빨라집니다.",
           "미국은 2004년 에페드린이 든 건강보조식품을 금지했고, 같은 성분이라 한약도 용량과 대상 관리가 중요합니다.",
           "국내 지침은 하루 마황 4.5~7.5 g 이내, 최대 6개월, 건강한 성인에게 쓰도록 제안했습니다.",
           "심장·혈압·갑상선·당뇨 질환이 있거나 약을 드시면 반드시 먼저 알리고, 처방에 마황이 있는지 확인하세요."],
 indiv="체질과 나이, 병력, 복용 중인 약에 따라 마황이 맞는지가 달라지므로, 반드시 진찰을 받고 처방 구성을 정하시기 바랍니다.",
 refs_note="서식은 Vancouver(저자. 제목. 학술지. 연도;권(호):쪽. DOI. PMID)로 통일했습니다. 6편 중 3편이 2021년 이후 문헌이며, 마황 시험은 대부분 규모가 작고 6~9개월 이내였습니다.",
 refs=REFS,
 about={"@type": "MedicalTherapy", "name": "마황(에페드라) 함유 다이어트 한약", "alternateName": ["ephedra", "ma huang", "mahuang", "마황 다이어트 한약", "에페드린"]},
 list_title="다이어트 한약에 쓰는 마황, 안전할까요?",
 list_summary="마황의 체중 감량 폭, 흔한 이상반응, 미국 금지 배경, 국내 안전 사용 기준과 복용 전 확인할 점을 메타분석과 국내 지침으로 정리했습니다.",
)
if __name__ == "__main__":
    bc.build(CFG)
