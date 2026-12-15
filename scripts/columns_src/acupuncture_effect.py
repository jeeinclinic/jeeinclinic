# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build_column as bc

TITLE = "침치료는 어떤 효과가 있나요? — 코크란 리뷰와 메타분석으로 본 통증 감소 폭, 지속 기간, 이상반응"
S_MU = ("Mu J 외, 만성 비특이적 요통 침 치료 코크란 리뷰, Cochrane Database Syst Rev 2020", "https://www.cochrane.org/evidence/CD013814_acupuncture-chronic-non-specific-low-back-pain-lbp")
S_VICK = ("Vickers AJ 외, 만성 통증 침 치료 개별환자자료 메타분석, J Pain 2018", "https://portal.fis.tum.de/en/publications/acupuncture-for-chronic-pain-update-of-an-individual-patient-data/")
S_MAC = ("MacPherson H 외, 침 치료 효과의 지속성 메타분석, Pain 2017", "https://pubmed.ncbi.nlm.nih.gov/27764035/")
S_YU = ("Yu H 외, 만성 일차성 요통 침습 치료(침·건침) 체계적 문헌고찰, J Occup Rehabil 2023", "https://doi.org/10.1007/s10926-023-10125-3")
S_LEE = ("Lee S 외, 아시혈과 근막 트리거포인트의 유사성, Front Neurosci 2022", "https://doi.org/10.3389/fnins.2022.947884")
S_DACH = ("Dach F 외, 요통 근막통증의 건침 체계적 문헌고찰, Arq Neuropsiquiatr 2023", "https://doi.org/10.1055/s-0043-1777731")

QA = [
 dict(q="침치료는 어떤 효과가 있나요?",
  paras=["침치료는 가느다란 침으로 경혈을 자극하는 한의 치료이며, 만성 통증 연구에서 통증 감소가 보고되었습니다. 다만 효과의 크기는 비교 대상에 따라 달라집니다.",
         "만성 통증 환자 2만여 명(39개 시험)의 개별 자료를 합친 분석에서 침 치료군은 가짜침 대조군과 무치료 대조군보다 통증 감소가 컸습니다. 연구진은 통증 감소를 위약 효과만으로는 설명할 수 없다고 보면서, 정확한 혈자리 자침의 특이적 효과 외의 요인도 기여한다고 밝혔습니다."],
  bullets=["대상 질환: 비특이적 근골격계 통증, 골관절염, 만성 두통, 어깨 통증입니다.",
           "연구 결과는 집단의 평균이며, 개인에게 같은 폭의 효과가 나타난다는 뜻은 아닙니다."],
  srcs=[S_VICK]),
 dict(q="침치료는 통증을 얼마나 줄이나요?",
  paras=["만성 요통을 다룬 2020년 코크란 리뷰에서 침치료는 무치료보다 통증이 평균 20.32점(100점 기준) 낮았고, 임상적으로 의미 있는 수준이었습니다.",
         "같은 리뷰는 33개 연구, 8,270명을 분석했습니다."],
  tables=[("만성 요통 침치료 통증 감소 폭(치료 직후, 100점 기준, 코크란 2020)", ["비교 대상", "침이 더 낮춘 통증 점수", "분석 규모", "근거 확실성"], [
      ["무치료", "20.32점", "4개 시험, 366명", "중등도"],
      ["통상 치료", "10.26점", "5개 시험, 1,054명", "낮음"]])],
  after=["리뷰 저자들은 근거 확실성을 매우 낮음에서 중등도까지로 평가했습니다. 2023년 WHO 지침 근거 문헌고찰에서도 침·건침 같은 침습 치료의 근거 확실성은 모든 결과에서 낮거나 매우 낮았습니다."],
  srcs=[S_MU, S_YU]),
 dict(q="침치료 효과는 얼마나 오래 가나요?",
  paras=["치료 종료 뒤 12개월 동안 효과가 크게 줄지 않았다는 분석이 있으며, 무침 대조 비교에서 침의 이득이 약 90% 유지되었습니다.",
         "환자 17,922명(29개 시험)을 분석한 2017년 연구의 추정치입니다."],
  bullets=["2018년 개별환자자료 분석에서는 1년 시점에 효과가 약 15% 감소하는 데 그쳤습니다.",
           "지속 기간은 통증의 원인과 기간, 치료 횟수에 따라 사람마다 다릅니다."],
  srcs=[S_MAC, S_VICK]),
 dict(q="허리가 아픈데 왜 다리에도 침을 놓나요?",
  paras=["한의학에서는 허리를 지나는 경락(기혈이 흐르는 길)이 다리와 발로 이어져 있다고 보기 때문에, 허리가 아프면 허리와 연결된 다리의 경혈에도 침을 놓습니다.",
         "침·뜸·부항은 아픈 부위뿐 아니라 그 부위와 연결된 경락선상의 경혈에도 함께 사용합니다. 허리 통증에 다리 경혈을 쓰는 것도 같은 원리입니다."],
  bullets=["아픈 곳에서 먼 곳의 경혈을 고르는 방식을 원위취혈, 아픈 곳 가까이의 경혈을 고르는 방식을 근위취혈이라고 부릅니다.",
           "지인한의원은 원위취혈과 근위취혈을 함께 씁니다. 허리가 아프면 허리 주변과 다리의 경혈에 같이 침을 놓는 식입니다."]),
 dict(q="아시혈, 트리거포인트, 손발 경혈 침은 어떻게 다른가요?",
  paras=["아시혈은 눌렀을 때 아픈 곳, 트리거포인트는 근육에서 유난히 뭉친 곳, 손발 경혈은 손과 발에 있는 경혈로, 침 놓을 위치를 정하는 기준이 서로 다릅니다."],
  tables=[("침 위치를 정하는 방식", ["방식", "침 놓는 위치", "특징"], [
      ["아시혈 요법", "눌렀을 때 아프거나 불편한 곳, 통증이 있는 바로 그 부위", "아픈 곳을 직접 치료하는 방식입니다."],
      ["트리거포인트(TP) 요법", "근육에서 특히 뭉치고 단단한 곳", "많이 뭉친 부위를 찾아 풀어 주는 방식입니다."],
      ["손발 경혈 침 (사암침·주행침)", "손과 발의 경혈", "아픈 곳에서 떨어진 손발의 경혈을 자극하는 방식입니다."]])],
  after=["아시혈과 트리거포인트는 겹치는 부분이 많고, 2022년 논문은 근육 통증에서는 둘을 구별하기 어렵다고 정리했습니다.",
         "트리거포인트에 침을 놓는 건침 치료는 요통에서 통증을 줄였다는 보고가 있으나, 개별 연구 수가 적고 근거 확실성은 낮은 편입니다."],
  srcs=[S_LEE, S_DACH, S_YU]),
 dict(q="지인한의원에서는 침을 어떻게 놓나요?",
  paras=["이은혜 대표원장은 한 가지 방식만 쓰지 않고 한 환자에게 아시혈, 트리거포인트, 손발 경혈 침을 필요한 조합으로 섞어 치료합니다. 지인한의원은 2010년 개원 이후 부천 중동에서 진료하고 있습니다."],
  steps=["어디가 어떻게 아픈지, 언제 심해지는지 여쭙고 아픈 곳을 직접 눌러 확인합니다.",
         "근육이 많이 뭉친 곳이 있는지 찾습니다.",
         "통증 부위 가까이의 경혈(근위취혈)과 연결된 경락선상·손발의 먼 경혈(원위취혈)을 함께 고릅니다.",
         "치료 후 반응을 확인하면서 다음 치료의 조합을 조정합니다."],
  after=["같은 요통이어도 아픈 위치와 양상에 따라 조합은 달라집니다."]),
 dict(q="침치료를 받으면 이상반응은 없나요?",
  paras=["침치료에서도 침 놓은 자리 통증, 멍, 혈종, 출혈 같은 이상반응이 생길 수 있고, 연구에서 보고된 이상반응은 대부분 경미하거나 중등도였습니다."],
  bullets=["코크란 리뷰에서 가짜침 비교 시 이상반응 발생률은 비슷한 것으로 보였습니다(상대위험 0.68, 95% 신뢰구간 0.46–1.01).",
           "고령자 1개 시험에서는 침 치료군 46명 중 2명(4.3%)에게 피하혈종이 있었습니다.",
           "혈액을 묽게 하는 약을 복용 중이거나 출혈 경향이 있으면 침치료 전에 알려 주세요."],
  srcs=[S_MU, S_YU]),
]

REFS = [
 dict(name="Acupuncture for chronic nonspecific low back pain", author="Mu J, et al.", journal="Cochrane Database of Systematic Reviews", year="2020", doi="10.1002/14651858.CD013814",
  vancouver="Mu J, Furlan AD, Lam WY, Hsu MY, Ning Z, Lao L. Acupuncture for chronic nonspecific low back pain. Cochrane Database Syst Rev. 2020;(12):CD013814. doi:10.1002/14651858.CD013814."),
 dict(name="Systematic review to inform a WHO clinical practice guideline: benefits and harms of needling therapies for chronic primary low back pain in adults", author="Yu H, et al.", journal="Journal of Occupational Rehabilitation", year="2023", doi="10.1007/s10926-023-10125-3",
  vancouver="Yu H, Wang D, Verville L, Southerst D, Bussières A, Gross DP, et al. Systematic review to inform a World Health Organization (WHO) clinical practice guideline: benefits and harms of needling therapies for chronic primary low back pain in adults. J Occup Rehabil. 2023;33:661-672. doi:10.1007/s10926-023-10125-3."),
 dict(name="Acupuncture for chronic pain: update of an individual patient data meta-analysis", author="Vickers AJ, et al.", journal="The Journal of Pain", year="2018", url="https://portal.fis.tum.de/en/publications/acupuncture-for-chronic-pain-update-of-an-individual-patient-data/",
  vancouver="Vickers AJ, et al.; Acupuncture Trialists' Collaboration. Acupuncture for chronic pain: update of an individual patient data meta-analysis. J Pain. 2018;19(5):455-474."),
 dict(name="The persistence of the effects of acupuncture after a course of treatment: a meta-analysis of patients with chronic pain", author="MacPherson H, et al.", journal="Pain", year="2017", doi="10.1097/j.pain.0000000000000747",
  vancouver="MacPherson H, et al. The persistence of the effects of acupuncture after a course of treatment: a meta-analysis of patients with chronic pain. Pain. 2017;158(5):784-793. doi:10.1097/j.pain.0000000000000747. PMID: 27764035."),
 dict(name="Similarities between Ashi acupoints and myofascial trigger points: exploring the relationship between body surface treatment points", author="Lee S, Lee IS, Chae Y", journal="Frontiers in Neuroscience", year="2022", doi="10.3389/fnins.2022.947884",
  vancouver="Lee S, Lee IS, Chae Y. Similarities between Ashi acupoints and myofascial trigger points: exploring the relationship between body surface treatment points. Front Neurosci. 2022;16:947884. doi:10.3389/fnins.2022.947884."),
 dict(name="Treating myofascial pain with dry needling: a systematic review for the best evidence-based practices in low back pain", author="Dach F, Ferreira KS", journal="Arquivos de Neuro-Psiquiatria", year="2023", doi="10.1055/s-0043-1777731",
  vancouver="Dach F, Ferreira KS. Treating myofascial pain with dry needling: a systematic review for the best evidence-based practices in low back pain. Arq Neuropsiquiatr. 2023;81(12):1169-1178. doi:10.1055/s-0043-1777731."),
]

CFG = dict(
 slug="acupuncture-effect", date="2026-12-15", reviewed="2026-12-15", topic="침치료", crumb="침 치료",
 title_tag=TITLE + " | 부천 지인한의원 원장 칼럼",
 desc="침치료의 효과를 코크란 리뷰(33개 연구, 8,270명)와 메타분석으로 정리합니다. 무치료 대비 통증 감소 폭, 12개월 지속 기간, 이상반응, 지인한의원의 침 놓는 방식을 안내합니다.",
 h1_plain=TITLE,
 h1_html='침치료는 어떤 효과가 있나요?<span style="display:block;font-size:14px;font-weight:500;color:var(--ink-soft);margin-top:8px">코크란 리뷰와 메타분석으로 본 통증 감소 폭, 지속 기간, 이상반응</span>',
 patient_q="허리가 아파서 침을 맞고 있는데, 침은 어떤 효과가 있나요? 왜 아픈 곳이 아닌 다리에도 침을 놓으세요?",
 lead="침치료는 만성 통증 연구에서 통증 감소가 보고되었고, 무치료와 비교하면 통증이 뚜렷하게 낮았습니다. 지인한의원은 아픈 곳, 뭉친 곳, 손발 경혈에 가까운 경혈(근위취혈)과 먼 경혈(원위취혈)을 함께 사용해 환자분께 맞게 조합합니다.",
 fig=("/images/column-acupuncture-effect.webp", "침치료는 어떤 효과가 있나요?라는 원장 칼럼 표지 이미지. 피부에 가느다란 침 세 개가 놓여 있다.", 1000, 1000, "※ 이해를 돕기 위한 이미지입니다."),
 qa=QA,
 summary5=["침치료는 만성 통증 연구 39개 시험(20,827명)에서 통증 감소가 보고되었습니다.",
           "만성 요통에서 무치료보다 통증이 평균 20.32점(100점 기준) 낮았습니다.",
           "치료 종료 뒤 12개월 동안 효과가 크게 줄지 않았다는 분석이 있습니다.",
           "허리 통증에 다리 경혈을 쓰는 것은 연결된 경락선상의 경혈을 함께 쓰는 한의학 원리입니다.",
           "침 놓은 자리의 통증이나 멍이 생길 수 있고, 혈액을 묽게 하는 약을 드시면 미리 알려 주세요."],
 indiv="통증의 원인과 기간, 나이, 복용 중인 약에 따라 같은 침치료도 반응이 다르니, 진찰을 받으신 뒤 침 놓는 방식과 조합을 정하시기 바랍니다.",
 refs_note="서식은 Vancouver(저자. 제목. 학술지. 연도;권(호):쪽. DOI. PMID)로 통일했습니다. 6편 중 3편이 2021년 이후 문헌입니다.",
 refs=REFS,
 about={"@type": "MedicalTherapy", "name": "침 치료(침구 치료)", "alternateName": ["acupuncture", "dry needling", "요통 침 치료"]},
 list_title="침치료는 어떤 효과가 있나요?",
 list_summary="코크란 리뷰와 메타분석으로 침치료의 통증 감소 폭·지속 기간·이상반응을 정리하고, 아시혈·트리거포인트·손발 경혈과 근위·원위취혈을 조합하는 지인한의원의 방식을 안내합니다.",
)
if __name__ == "__main__":
    bc.build(CFG)
