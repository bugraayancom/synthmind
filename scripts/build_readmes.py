"""Generate per-language README files (es/fr/de/pt/it/zh/ja).

The English and Turkish READMEs are hand-written; this script builds a
compact translated cover page for the remaining languages, retaining
the canonical badges, hero PNG, code block and bibtex citation.
"""

from __future__ import annotations

from pathlib import Path

LANGS = {
    "es": ("Idiomas", "Aviso", "Español"),
    "fr": ("Langues", "Avertissement", "Français"),
    "de": ("Sprachen", "Hinweis", "Deutsch"),
    "pt": ("Idiomas", "Aviso", "Português"),
    "it": ("Lingue", "Avvertenza", "Italiano"),
    "zh": ("语言", "免责声明", "中文"),
    "ja": ("言語", "免責事項", "日本語"),
}

INTRO = {
    "es": "**synthmind** es una biblioteca de Python para investigación y enseñanza en psicología clínica.",
    "fr": "**synthmind** est une bibliothèque Python pour la recherche et l'enseignement en psychologie clinique.",
    "de": "**synthmind** ist eine Python-Bibliothek für Forschung und Lehre in der klinischen Psychologie.",
    "pt": "**synthmind** é uma biblioteca Python para pesquisa e ensino em psicologia clínica.",
    "it": "**synthmind** è una libreria Python per la ricerca e l'insegnamento in psicologia clinica.",
    "zh": "**synthmind** 是一个面向临床心理学研究与教学的 Python 库。",
    "ja": "**synthmind** は臨床心理学の研究および教育向けの Python ライブラリです。",
}

DESC = {
    "es": "Genera pacientes sintéticos clínicamente realistas con trastornos al estilo del DSM-5 y simula ocho protocolos de psicoterapia (TCC, TDC, PE, EMDR, IPT, ACT, MBCT y psicodinámica breve).",
    "fr": "Elle génère des patients synthétiques cliniquement réalistes avec des troubles de type DSM-5 et simule huit protocoles psychothérapeutiques (TCC, TCD, PE, EMDR, IPT, ACT, MBCT, psychodynamique brève).",
    "de": "Sie erzeugt klinisch realistische synthetische Patienten mit DSM-5-Diagnosen und simuliert acht evidenzbasierte Psychotherapieprotokolle (KVT, DBT, PE, EMDR, IPT, ACT, MBCT, Kurzzeit-psychodynamisch).",
    "pt": "Gera pacientes sintéticos clinicamente realistas com transtornos no estilo DSM-5 e simula oito protocolos de psicoterapia (TCC, DBT, PE, EMDR, IPT, ACT, MBCT, psicodinâmica breve).",
    "it": "Genera pazienti sintetici clinicamente realistici con diagnosi in stile DSM-5 e simula otto protocolli psicoterapeutici (TCC, DBT, PE, EMDR, IPT, ACT, MBCT, psicodinamica breve).",
    "zh": "生成具有 DSM-5 风格诊断的临床真实合成患者，并模拟八种循证心理治疗方案（CBT、DBT、PE、EMDR、IPT、ACT、MBCT、短程心理动力学治疗）。",
    "ja": "DSM-5 形式の診断を持つ臨床的にリアルな合成患者を生成し、8 種類のエビデンスに基づく心理療法プロトコル（CBT、DBT、PE、EMDR、IPT、ACT、MBCT、短期力動的療法）をシミュレートします。",
}

DISC = {
    "es": "synthmind es una herramienta de investigación y enseñanza. Los pacientes generados aquí **no son reales**; las cifras mostradas **no pueden usarse como recomendaciones clínicas**. Para la atención del paciente, consulte siempre a un especialista cualificado y registrado.",
    "fr": "synthmind est un outil de recherche et d'enseignement. Les patients générés **ne sont pas réels** ; les chiffres affichés **ne peuvent pas servir de recommandations cliniques**. Consultez toujours un spécialiste agréé pour la prise en charge des patients.",
    "de": "synthmind ist ein Forschungs- und Lehrwerkzeug. Die erzeugten Patienten sind **nicht real**; die angezeigten Zahlen **dürfen nicht als klinische Empfehlung verwendet werden**. Wenden Sie sich für die Patientenversorgung stets an eine qualifizierte Fachperson.",
    "pt": "synthmind é uma ferramenta de pesquisa e ensino. Os pacientes gerados aqui **não são reais**; os números exibidos **não podem ser usados como recomendações clínicas**. Para o cuidado do paciente, consulte sempre um especialista registrado.",
    "it": "synthmind è uno strumento di ricerca e didattica. I pazienti generati qui **non sono reali**; i numeri mostrati **non possono essere usati come raccomandazioni cliniche**. Per la cura dei pazienti, consultate sempre uno specialista qualificato e registrato.",
    "zh": "synthmind 是一款研究与教学工具。此处生成的患者 **并非真实病例**；所显示的数值 **不能作为临床建议**。患者诊疗请始终咨询具有合法资质的注册专业人员。",
    "ja": "synthmind は研究および教育用ツールです。ここで生成される患者は **実在しません**。表示される数値は **臨床的な推奨として使用できません**。患者の診療については、必ず資格を持つ登録専門家にご相談ください。",
}

INSTALL = {
    "es": "Instalación", "fr": "Installation", "de": "Installation",
    "pt": "Instalação", "it": "Installazione", "zh": "安装", "ja": "インストール",
}

QUICK = {
    "es": "Recorrido de 60 segundos",
    "fr": "Tour en 60 secondes",
    "de": "60-Sekunden-Tour",
    "pt": "Tour de 60 segundos",
    "it": "Tour di 60 secondi",
    "zh": "60 秒快速概览",
    "ja": "60 秒ツアー",
}

CITATION = {
    "es": "Citación", "fr": "Citation", "de": "Zitation", "pt": "Citação",
    "it": "Citazione", "zh": "引用", "ja": "引用",
}

LICENSE_LINE = {
    "es": "MIT — véase `LICENSE`.",
    "fr": "MIT — voir `LICENSE`.",
    "de": "MIT — siehe `LICENSE`.",
    "pt": "MIT — veja `LICENSE`.",
    "it": "MIT — vedere `LICENSE`.",
    "zh": "MIT — 详见 `LICENSE`。",
    "ja": "MIT — `LICENSE` を参照してください。",
}

ALL_LANGS = ["en", "tr", "es", "fr", "de", "pt", "it", "zh", "ja"]
NAMES = {"en": "English", "tr": "Türkçe", "es": "Español", "fr": "Français",
         "de": "Deutsch", "pt": "Português", "it": "Italiano", "zh": "中文",
         "ja": "日本語"}


def selector(active: str) -> str:
    parts = []
    for code in ALL_LANGS:
        link = f"[{NAMES[code]}](README.{code}.md)" if code != "en" else f"[{NAMES[code]}](README.md)"
        if code == active:
            link = f"**{NAMES[code]}**"
        parts.append(link)
    label = LANGS.get(active, ("Languages",))[0]
    return f"> **{label}:** " + " · ".join(parts)


CODE_BLOCK = """\
```python
import synthmind as sm

cohort = sm.DistributionGenerator(
    primary_diagnosis="major_depressive_disorder", seed=42,
).sample(80)

trial = sm.ParallelTrial(
    cohort=cohort,
    arms={
        "waitlist": sm.cbt_intervention(
            sessions_total=4, sessions_per_week=0.25,
            homework_minutes_per_week=0,
            expected_adherence=0.95, name="Waitlist (sham)",
        ),
        "active": sm.cbt_intervention(),
    },
    simulator=sm.Simulator(
        adherence=sm.WeibullDropout(),
        engine=sm.SymptomTrajectoryEngine(),
    ),
    duration_weeks=12,
    primary_biomarker="phq9",
)
result = trial.run(seed=7)
print(result.intention_to_treat())
```
"""

BIBTEX = """\
```bibtex
@software{ayan2026synthmind,
  author  = {Ayan, Buğra},
  title   = {synthmind: synthetic patients and psychotherapy
             simulation for clinical psychology},
  version = {0.1.0},
  year    = {2026},
  url     = {https://github.com/bugraayancom/synthmind},
}
```
"""


def render(lang: str) -> str:
    label, disc_label, _ = LANGS[lang]
    return f"""# synthmind

[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-97%20passing-brightgreen.svg)](tests)
[![Code style: ruff](https://img.shields.io/badge/lint-ruff-46aef7.svg)](https://github.com/astral-sh/ruff)

{selector(lang)}

![synthmind hero](assets/hero.png)

{INTRO[lang]} {DESC[lang]}

> **{disc_label}.** {DISC[lang]}

## {INSTALL[lang]}

```bash
pip install -e ".[viz,causal,app,dev]"
```

```bash
pip install -e ".[app]"
streamlit run app/streamlit_app.py
```

## {QUICK[lang]}

{CODE_BLOCK}

![Mean PHQ-9 trajectory](assets/rct_trajectory.png)

## {CITATION[lang]}

{BIBTEX}

## License

{LICENSE_LINE[lang]}
"""


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    for lang in ("es", "fr", "de", "pt", "it", "zh", "ja"):
        (root / f"README.{lang}.md").write_text(render(lang), encoding="utf-8")
        print("wrote", f"README.{lang}.md")


if __name__ == "__main__":
    main()
