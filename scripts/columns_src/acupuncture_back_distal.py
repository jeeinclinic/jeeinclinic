# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build_column as bc

TITLE = "침은 어떤 효과가 있나요? 허리가 아픈데 왜 다리에도 침을 맞나요? — 요통 연구로 본 침 치료와 아시혈·트리거포인트·손발 경혈"
S_MU = ("Mu J 외, 만성 비특이적 요통 침 치료 코크란 리뷰, Cochrane Database Syst Rev 2020", "https://www.cochrane.org/evidence/CD013814_acupuncture-chronic-non-specific-low-back-pain-lbp")
S_VICK = ("Vickers AJ 외, 만성 통증 침 치료 개별환자자료 메타분석, J Pain 2018", "https://portal.fis.tum.de/en/publications/acupuncture-for-chronic-pain-update-of-an-individual-patient-data/")
S_MAC = ("MacPherson H 외, 침 치료 효과의 지속성 메타분석, Pain 2017", "https://pubmed.ncbi.nlm.nih.gov/27764035/")
S_YU = ("Yu H 외, 만성 일차성 요통 침습 치료(침·건침) 체계적 문헌고찰, J Occup Rehabil 2023", "https://doi.org/10.1007/s10926-023-10125-3")
S_LEE = ("Lee S 외, 아시혈과 근막 트리거포인트의 유사성, Front Neurosci 2022", "https://doi.org/10.3389/fnins.2022.947884")
S_DACH = ("Dach F 외, 요통 근막통증의 건침 체계적 문헌고찰, Arq Neuropsiquiatr 2023", "https://doi.org/10.1055/s-0043-1777731")
S_CHAN = ("Chan S 외, 급성 요통 원위취혈 vs 국소취혈 무작위대조시험 계획서, J Tradit Chin Med Sci 2024", "https://doaj.org/article/e1298d7b3bbc4944be0ffda56a3c7e71")

QA = [
 dict(q="침은 어떤 효과가 있나요?",
  paras=["침은 근골격계 통증 연구에서 통증 감소가 보고되어 왔습니다. 다만 가짜침과 비교한 차이는 무치료와 비교한 차이보다 작게 나타났고, 연구마다 근거의 확실성도 다릅니다.",
         "만성 통증 환자 2만여 명(39개 시험)의 개별 자료를 분석한 연구에서 침 치료군은 가짜침 대조군과 무치료 대조군보다 통증 감소가 컸습니다. 연구진은 이 감소를 위약 효과만으로는 설명할 수 없다고 보면서, 정확한 혈자리 자침의 특이적 효과 외의 요인도 기여한다고 밝혔습니다."],
  bullets=["만성 요통만 따로 본 2020년 코크란 리뷰(33개 연구, 8,270명)에서 침은 무치료보다 통증과 기능이 나았고(근거 확실성 중등도), 가짜침과 비교한 통증 차이는 임상적으로 의미 있는 기준(15점)에 미치지 못했습니다.",
           "2023년 WHO 지침 근거 문헌고찰에서는 침·건침 같은 침습 치료의 근거 확실성이 모든 결과에서 낮거나 매우 낮은 수준으로 평가되었습니다.",
           "효과가 얼마나 이어지는지 본 분석에서는 치료 종료 뒤 12개월 동안 효과가 크게 줄지 않는 것으로 나타났습니다."],
  after=["이 결과들은 연구 집단의 평균입니다. 개인에게 같은 효과가 나타난다는 뜻은 아닙니다."],
  srcs=[S_VICK, S_MU, S_YU, S_MAC]),
 dict(q="허리가 아픈데 왜 다리에도 침을 맞나요?",
  paras=["한의학에서는 허리의 통증을 허리 부위만의 문제로 보지 않고, 허리를 지나는 경락(기혈이 흐르는 길)이 다리와 발로 이어져 있다고 봅니다. 그래서 허리가 아플 때 허리와 함께 연결된 다리의 경혈에도 침을 놓는 경우가 있습니다.",
         "침·뜸·부항은 아픈 부위뿐 아니라 그 부위와 연결된 경락선상의 경혈에도 함께 사용합니다. 허리 통증에 다리 경혈을 쓰는 것도 같은 원리입니다."],
  bullets=["아픈 곳에서 먼 곳의 경혈을 쓰는 방식을 원위취혈(먼 곳 경혈 선택)이라고 부릅니다.",
           "원위취혈과 아픈 곳 주변 경혈을 직접 비교하는 무작위대조시험은 2024년에야 계획서가 발표된 단계라, 어느 쪽이 더 낫다고 말할 수 있는 근거는 아직 충분하지 않습니다.",
           "그래서 지인한의원은 어느 한 방식만 고집하지 않고, 환자분의 통증 양상을 보고 조합을 정합니다."],
  srcs=[S_CHAN]),
 dict(q="아시혈, 트리거포인트, 손발 경혈 침은 어떻게 다른가요?",
  paras=["침 치료에는 침을 놓는 위치를 정하는 방식이 여러 가지 있고, 한 환자에게 여러 방식을 섞어 쓰기도 합니다. 대표적인 세 가지는 다음과 같습니다."],
  tables=[("침 위치를 정하는 방식", ["방식", "침 놓는 위치", "특징"], [
      ["아시혈 요법", "눌렀을 때 아프거나 불편한 곳, 통증이 있는 바로 그 부위", "아픈 곳을 직접 치료하는 방식입니다."],
      ["트리거포인트(TP) 요법", "근육에서 특히 뭉치고 단단한 곳", "많이 뭉친 부위를 찾아 풀어 주는 방식입니다."],
      ["손발 경혈 침 (사암침·주행침)", "손과 발의 경혈", "아픈 곳에서 떨어진 손발의 경혈을 자극하는 방식입니다."]])],
  after=["아시혈과 트리거포인트는 서로 겹치는 부분이 많습니다. 2022년 논문은 근육 통증에서는 이 둘을 구별하기 어렵다고 정리했습니다.",
         "트리거포인트에 침을 놓는 건침 치료는 요통에서 통증을 줄였다는 보고가 있으나, 개별 연구 수가 적고 근거 확실성은 낮은 편입니다."],
  srcs=[S_LEE, S_DACH, S_YU]),
 dict(q="지인한의원에서는 침을 어떻게 놓나요?",
  paras=["한 가지 방식만 쓰지 않고 한 환자에게 아시혈, 트리거포인트, 손발 경혈 침을 필요한 조합으로 섞어 치료합니다. 이은혜 대표원장은 2010년 개원 이후 부천 중동에서 진료하고 있습니다."],
  steps=["어디가 어떻게 아픈지, 언제 심해지는지 여쭙고 아픈 곳을 직접 눌러 확인합니다.",
         "근육이 많이 뭉친 곳이 있는지 찾습니다.",
         "통증 부위와 연결된 경락선상의 경혈과 손발의 경혈을 함께 고릅니다.",
         "치료 후 반응을 확인하면서 다음 치료의 조합을 조정합니다."],
  after=["같은 요통이어도 아픈 위치와 양상에 따라 조합은 달라집니다."]),
 dict(q="침을 맞으면 이상반응은 없나요?",
  paras=["침 치료에서도 이상반응이 생길 수 있고, 연구에서 보고된 것은 대부분 경미하거나 중등도였습니다."],
  bullets=["코크란 리뷰에서 침 치료군의 이상반응으로는 침 놓은 자리 통증, 멍, 혈종, 출혈이 언급되었습니다.",
           "고령자 1개 시험에서는 침 치료군 46명 중 2명(4.3%)에게 피하혈종이 있었습니다.",
           "혈액을 묽게 하는 약을 복용 중이거나 출혈 경향이 있으면 침 치료 전에 꼭 알려 주세요."],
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
 slug="acupuncture-low-back-distal", date="2026-12-15", reviewed="2026-12-15", topic="침치료", crumb="침 치료",
 title_tag=TITLE + " | 부천 지인한의원 원장 칼럼",
 desc="침 치료의 효과와 근거 수준을 코크란 리뷰·WHO 지침 근거 문헌고찰로 정리하고, 허리가 아플 때 다리에도 침을 놓는 이유와 아시혈·트리거포인트·손발 경혈 방식의 차이를 안내합니다.",
 h1_plain=TITLE,
 h1_html='침은 어떤 효과가 있나요?<br><em style="font-style:normal;color:var(--seal)">허리가 아픈데 왜 다리에도 침을 맞나요?</em><span style="display:block;font-size:14px;font-weight:500;color:var(--ink-soft);margin-top:8px">요통 연구로 본 침 치료와 아시혈·트리거포인트·손발 경혈</span>',
 patient_q="허리가 아파서 침을 맞는데 다리에도 침을 놓으세요. 침은 어떤 효과가 있고, 왜 아픈 곳이 아닌 다리에 놓는 건가요?",
 lead="침은 근골격계 통증에서 통증 감소가 보고되었지만 가짜침과의 차이는 작아서, 효과의 크기와 근거 수준을 함께 보셔야 합니다. 허리가 아플 때 다리에도 침을 놓는 것은 허리와 연결된 경락선상의 경혈을 함께 쓰는 한의학의 치료 원리 때문이며, 지인한의원에서는 아픈 곳, 뭉친 곳, 손발 경혈을 환자분께 맞게 조합합니다.",
 fig=None,
 qa=QA,
 summ=None,
 summary5=["침은 만성 통증에서 통증 감소가 보고되었으나, 가짜침과의 차이는 작았습니다.",
           "허리 통증에 다리 경혈을 쓰는 것은 허리와 연결된 경락선상의 경혈을 함께 쓰는 원리입니다.",
           "아픈 곳(아시혈), 뭉친 곳(트리거포인트), 손발 경혈은 위치를 정하는 방식이 서로 다릅니다.",
           "지인한의원은 이 방식들을 한 환자에게 필요한 조합으로 섞어 치료합니다.",
           "침 놓은 자리의 통증이나 멍이 생길 수 있고, 항응고제를 드시면 미리 알려 주세요."],
 indiv="통증의 위치와 원인, 나이와 복용 중인 약에 따라 사람마다 반응이 다르므로, 진찰 후 침 놓는 방식과 조합을 정합니다.",
 refs_note="서식은 Vancouver(저자. 제목. 학술지. 연도;권(호):쪽. DOI. PMID)로 통일했습니다. 6편 중 3편이 2021년 이후 문헌입니다.",
 refs=REFS,
 about={"@type": "MedicalTherapy", "name": "침 치료(침구 치료)", "alternateName": ["acupuncture", "dry needling", "요통 침 치료"]},
 list_title="침은 어떤 효과가 있나요? 허리가 아픈데 왜 다리에도 침을 맞나요?",
 list_summary="코크란 리뷰와 WHO 지침 근거 문헌고찰로 침 치료의 효과와 근거 수준을 정리하고, 아시혈·트리거포인트·손발 경혈 방식과 지인한의원의 조합 방식을 안내합니다.",
)
if __name__ == "__main__":
    bc.build(CFG)
