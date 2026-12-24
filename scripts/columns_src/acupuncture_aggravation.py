# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build_column as bc

TITLE = "침치료 후에 더 아파지고 악화되는 경우는 왜 그럴까? — 침 뒤 반응 연구로 본 원인과 빈도"
S_WON = ("Won J 외, 한의사 침 치료 안전성 전향 설문(37,490건), BMC Complement Med Ther 2022", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9675262")
S_BAU = ("Bäumler P 외, 침 이상반응 체계적 문헌고찰·메타분석, BMJ Open 2021", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8422480")
S_WHI = ("White A 외, 침 뒤 이상반응 전향 조사(약 32,000건 진료), BMJ 2001", "https://pmc.ncbi.nlm.nih.gov/articles/PMC48133")
S_MAC = ("MacPherson H 외, 침 환자 보고 이상반응 전국 전향 설문, Qual Saf Health Care 2004", "https://pmc.ncbi.nlm.nih.gov/articles/PMC1743889")
S_MAR = ("Martín-Pintado-Zugasti A 외, 건침 뒤 뻐근함 무작위 시험, PM R 2015", "https://pubmed.ncbi.nlm.nih.gov/25836591/")
S_DIC = ("Diciolla NS 외, 건침 뒤 뻐근함에 대한 운동 무작위 시험, J Clin Med 2021", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8658482")

QA = [
 dict(q="침을 맞은 뒤에 오히려 더 아파질 수 있나요?",
  paras=["침을 맞은 뒤 침 놓은 자리나 원래 아프던 곳이 일시적으로 더 아파지는 경우가 있으며, 연구에서 침 뒤 증상 악화는 100명 중 1~2명 정도에서 보고되었습니다.",
         "영국에서 의사와 물리치료사가 한 침 치료 31,822건을 조사한 연구에서는 1만 건당 96건(약 1%)에서 증상 악화가 보고되었고, 그 가운데 약 70%는 이후 주된 증상이 좋아진 것으로 기록되었습니다.",
         "침 치료 이상반응을 다룬 21개 전향 연구의 종합 분석에서는 환자의 1.48%(95% 신뢰구간 0~5.90%)가 증상 악화를 겪었고, 연구마다 차이가 컸습니다."],
  srcs=[S_WHI, S_BAU]),
 dict(q="침 맞은 뒤 아픈 것은 어떤 반응 때문인가요?",
  paras=["침 뒤 아픈 이유는 한 가지로 정해져 있지 않고, 연구에서 확인된 것은 침 놓은 자리의 출혈·통증·멍 같은 국소 반응과 근육의 뻐근함, 나른함입니다.",
         "한국 한의사 222명이 37,490건의 침 치료를 기록한 조사에서 침 뒤 반응이 한 번이라도 있었던 치료는 1만 건당 1,205건(약 12%)이었고, 대부분 가벼웠습니다."],
  tables=[("침 뒤 반응의 빈도 (한국 한의사 조사, 37,490건)", ["반응", "건수(비율)", "의미"], [
      ["출혈", "1,969건(5.25%)", "침 놓은 자리의 출혈입니다. 이 조사에서 비율이 제일 높은 반응이었습니다."],
      ["침 놓은 자리 통증", "1,423건(3.80%)", "침 놓은 자리가 아픈 경우입니다."],
      ["멍", "951건(2.54%)", "피부 아래 출혈로 생긴 멍입니다."],
      ["저림 등 감각 이상", "605건(1.61%)", "침 놓은 부위나 그 주변의 저린 느낌입니다."],
      ["나른함", "77건(0.21%)", "침 뒤 기운이 없고 피곤한 느낌입니다."],
      ["침 놓은 곳이 아닌 다른 곳의 통증", "25건(0.07%)", "침 놓은 자리가 아닌 부위가 아팠던 경우입니다."],
      ["침 뒤 새로 생긴 증상", "10건(0.03%)", "치료 전에 없던 증상이 생긴 경우입니다."]])],
  after=["영국 환자 6,348명의 3개월 설문에서는 10.7%가 침 뒤 하나 이상의 불편을 보고했고, 흔했던 것은 심한 피로감, 침 놓은 자리 통증, 두통이었습니다.",
         "한국 조사에서 이상반응과 행정적 문제 가운데 약 72.9%가 침 치료로 생긴 것이 확실한 것으로 평가되었습니다. 나머지는 침과의 관련이 확실하지 않아, 침 뒤 아픈 것이 모두 침 때문이라고 단정하기는 어렵습니다."],
  srcs=[S_WON, S_MAC]),
 dict(q="침 맞은 뒤 뻐근하고 아픈 것은 얼마나 가나요?",
  paras=["침을 놓은 근육의 뻐근함은 연구에서 시간이 지나며 줄었고, 건강한 성인 90명 연구에서 침 직후의 통증 점수가 48시간째에는 거의 가라앉았습니다."],
  tables=[("침 뒤 근육 뻐근함을 다룬 연구", ["연구", "대상", "결과"], [
      ["Martín-Pintado-Zugasti 2015", "건강한 성인 90명, 승모근 건침 1회, 72시간 추적", "아무 처치를 받지 않은 군의 통증 점수(100점 만점)가 침 직후 34.8에서 48시간째 3.8로 내려갔습니다."],
      ["Diciolla 2021", "종아리 근육 건침을 받은 성인, 운동 방식 3가지 비교", "운동 방식에 따른 군 사이 차이는 없었고, 뻐근함은 모든 군에서 시술 뒤 6~12시간 사이에 호전되었습니다."]])],
  after=["두 연구는 침 대신 약물을 쓰지 않는 건침(dry needling)을 건강한 성인에게 시행한 연구여서, 아픈 환자가 침 치료를 받은 뒤의 경과와 같다고 볼 수는 없습니다."],
  srcs=[S_MAR, S_DIC]),
 dict(q="어떤 경우에 침 뒤 반응이 더 잘 생기나요?",
  paras=["혈액을 묽게 하는 항응고제를 먹고 있으면 침 뒤 출혈이나 멍이 생길 가능성이 높았고, 한국 조사에서는 여성이 남성보다 이상반응을 더 자주 보고했습니다."],
  bullets=["항응고제 복용: 출혈·멍은 항응고제를 먹는 경우 보정 승산비 1.26(95% 신뢰구간 1.06~1.50)로 높았습니다.",
           "성별: 한국 조사에서 여성이 남성보다 이상반응을 경험할 가능성이 컸습니다."],
  after=["출혈과 멍은 침을 놓은 자리에 생기는 반응이라, 복용 중인 약을 미리 알려 주시면 시술 전에 확인할 수 있습니다."],
  srcs=[S_WON]),
]

REFS = [
 dict(name="Safety of acupuncture by Korean Medicine Doctors: a prospective, practice-based survey of 37,490 consultations", author="Won J, et al.", journal="BMC Complementary Medicine and Therapies", year="2022", doi="10.1186/s12906-022-03782-z",
  vancouver="Won J, Lee JH, Bang H, Lee H. Safety of acupuncture by Korean Medicine Doctors: a prospective, practice-based survey of 37,490 consultations. BMC Complement Med Ther. 2022;22:300. doi:10.1186/s12906-022-03782-z. PMID: 36401264."),
 dict(name="Acupuncture-related adverse events: systematic review and meta-analyses of prospective clinical studies", author="Bäumler P, et al.", journal="BMJ Open", year="2021", doi="10.1136/bmjopen-2020-045961",
  vancouver="Bäumler P, Zhang W, Stübinger T, Irnich D. Acupuncture-related adverse events: systematic review and meta-analyses of prospective clinical studies. BMJ Open. 2021;11(9):e045961. doi:10.1136/bmjopen-2020-045961. PMID: 34489268."),
 dict(name="Efficacy of Exercise on Postneedling Soreness: A Randomized Controlled Trial", author="Diciolla NS, et al.", journal="Journal of Clinical Medicine", year="2021", doi="10.3390/jcm10235527",
  vancouver="Diciolla NS, Pérez-Clemente C, Cámara-Caballero M, Matienzo-Barreto A, Real-Rodríguez A, Torres-Lacomba M. Efficacy of Exercise on Postneedling Soreness: A Randomized Controlled Trial. J Clin Med. 2021;10(23):5527. doi:10.3390/jcm10235527."),
 dict(name="Ischemic Compression After Dry Needling of a Latent Myofascial Trigger Point Reduces Postneedling Soreness Intensity and Duration", author="Martín-Pintado-Zugasti A, et al.", journal="PM&R", year="2015", doi="10.1016/j.pmrj.2015.03.021",
  vancouver="Martín-Pintado-Zugasti A, Pecos-Martin D, Rodríguez-Fernández ÁL, et al. Ischemic Compression After Dry Needling of a Latent Myofascial Trigger Point Reduces Postneedling Soreness Intensity and Duration. PM R. 2015;7(10):1026-1034. doi:10.1016/j.pmrj.2015.03.021. PMID: 25836591."),
 dict(name="Patient reports of adverse events associated with acupuncture treatment: a prospective national survey", author="MacPherson H, et al.", journal="Quality & Safety in Health Care", year="2004", doi="10.1136/qshc.2003.009134",
  vancouver="MacPherson H, Scullion A, Thomas KJ, Walters S. Patient reports of adverse events associated with acupuncture treatment: a prospective national survey. Qual Saf Health Care. 2004;13(5):349-355. doi:10.1136/qshc.2003.009134. PMID: 15465938."),
 dict(name="Adverse events following acupuncture: prospective survey of 32 000 consultations with doctors and physiotherapists", author="White A, et al.", journal="BMJ", year="2001", doi="10.1136/bmj.323.7311.485",
  vancouver="White A, Hayhoe S, Hart A, Ernst E. Adverse events following acupuncture: prospective survey of 32 000 consultations with doctors and physiotherapists. BMJ. 2001;323(7311):485-486. doi:10.1136/bmj.323.7311.485. PMID: 11532840."),
]

CFG = dict(
 slug="acupuncture-aggravation", date="2026-12-24", reviewed="2026-12-24", topic="침치료", crumb="침 뒤 악화",
 title_tag=TITLE + " | 부천 지인한의원 원장 칼럼",
 desc="침치료 뒤 더 아파지거나 악화되는 경우가 얼마나 보고되는지, 출혈·침 자리 통증·멍·뻐근함·나른함 같은 반응의 빈도와 지속 시간, 반응이 더 잘 생기는 경우를 연구로 정리합니다.",
 h1_plain=TITLE,
 h1_html='침치료 후에 더 아파지고<br><em style="font-style:normal;color:var(--seal)">악화되는 경우는 왜 그럴까?</em><span style="display:block;font-size:14px;font-weight:500;color:var(--ink-soft);margin-top:8px">침 뒤 반응 연구로 본 원인과 빈도</span>',
 patient_q="침을 맞고 나서 오히려 더 아픈데, 왜 그런 건가요?",
 lead="침 뒤 증상이 일시적으로 더 심해지는 일은 연구에서 100명 중 1~2명 정도로 보고되었습니다. 이 글은 침 뒤의 출혈·침 자리 통증·멍·뻐근함·나른함이 어느 정도 빈도로 나타나는지와 얼마나 지속되는지, 어떤 경우에 더 잘 생기는지를 연구로 정리했습니다.",
 fig=("/images/column-acupuncture-aggravation.webp", "부천한의원 침치료", 1000, 890, "※ 이해를 돕기 위한 일러스트입니다."),
 qa=QA,
 summary5=["침 뒤 증상이 일시적으로 더 아파지는 경우는 연구에서 100명 중 1~2명 정도로 보고되었습니다.",
           "침 뒤 반응으로는 출혈, 침 놓은 자리 통증, 멍, 저림, 나른함이 비교적 자주 보고되었습니다.",
           "침 놓은 근육의 뻐근함은 연구에서 이틀 안에 거의 가라앉았습니다.",
           "혈액을 묽게 하는 약을 드시면 출혈이나 멍이 더 생길 수 있어 미리 알려 주셔야 합니다.",
           "한국 조사에서 침 뒤 반응은 대부분 가볍고 일시적인 것으로 보고되었습니다."],
 indiv="침 뒤 반응의 종류와 정도는 아픈 부위, 침 놓은 개수, 복용 중인 약에 따라 사람마다 다르니, 불편이 있으면 한의사와 상의해 주세요.",
 refs_note="서식은 Vancouver(저자. 제목. 학술지. 연도;권(호):쪽. DOI. PMID)로 통일했습니다. 6편 중 3편이 2021년 이후 문헌이며, 근육 뻐근함 연구는 건강한 성인 대상 건침 연구입니다.",
 refs=REFS,
 about={"@type": "MedicalTherapy", "name": "침 치료(침구 치료)", "alternateName": ["acupuncture", "침 뒤 악화", "침 이상반응", "침 맞고 아픈 이유", "침 뒤 통증"]},
 list_title="침치료 후에 더 아파지고 악화되는 경우는 왜 그럴까?",
 list_summary="침 뒤 증상 악화와 출혈·통증·멍·뻐근함 같은 반응의 빈도와 지속 시간, 반응이 더 잘 생기는 경우를 연구로 정리합니다.",
)
if __name__ == "__main__":
    bc.build(CFG)
