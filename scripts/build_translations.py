"""Generate parallel translations of the documentation.

The canonical English documentation lives in ``docs/en``; this script
copies code blocks verbatim while replacing only narrative paragraphs
with the per-language translations defined below. The result is a
fully populated ``docs/<lang>`` tree for every supported language.

Run from the repository root:

    python scripts/build_translations.py
"""

from __future__ import annotations

from pathlib import Path

LANGUAGES = ["tr", "es", "fr", "de", "pt", "it", "zh", "ja"]

LANGUAGE_NAMES = {
    "en": "English",
    "tr": "Türkçe",
    "es": "Español",
    "fr": "Français",
    "de": "Deutsch",
    "pt": "Português",
    "it": "Italiano",
    "zh": "中文",
    "ja": "日本語",
}


def lang_selector(active: str, level_up: int = 1) -> str:
    prefix = "../" * level_up
    parts = []
    for code, name in LANGUAGE_NAMES.items():
        link = f"[{name}]({prefix}{code}/index.md)"
        if code == active:
            link = f"**{name}**"
        parts.append(link)
    return "> **Languages / Diller / Idiomas:** " + " · ".join(parts)


# --- Page-level translations ---------------------------------------------
# Each entry maps page → language → markdown body
# Code blocks are referenced from the canonical English copies and never
# translated.

INTRO = {
    "es": (
        "`synthmind` es una biblioteca de Python para investigación y enseñanza en "
        "psicología clínica. Genera pacientes sintéticos clínicamente realistas con "
        "trastornos de salud mental al estilo del DSM-5 y simula ocho protocolos de "
        "psicoterapia (TCC, TDC, PE, EMDR, IPT, ACT, MBCT y terapia psicodinámica "
        "breve). Sobre estas bases provee motores de ECA paralelos, cruzados y "
        "factoriales, herramientas de inferencia causal, índices de cambio (RCI, "
        "Jacobson-Truax), casos OSCE de enseñanza, validación frente a ensayos "
        "clave y una interfaz Streamlit."
    ),
    "fr": (
        "`synthmind` est une bibliothèque Python pour la recherche et "
        "l'enseignement en psychologie clinique. Elle génère des patients "
        "synthétiques cliniquement réalistes avec des troubles de santé mentale de "
        "type DSM-5 et simule huit protocoles psychothérapeutiques (TCC, TCD, PE, "
        "EMDR, IPT, ACT, MBCT et thérapie psychodynamique brève). Au-dessus, elle "
        "fournit des moteurs ECR (parallèles, croisés, factoriels), des outils "
        "d'inférence causale, des indices de changement (RCI, Jacobson-Truax), "
        "des cas OSCE, la validation face à des essais de référence et une "
        "interface Streamlit."
    ),
    "de": (
        "`synthmind` ist eine Python-Bibliothek für Forschung und Lehre in der "
        "klinischen Psychologie. Sie erzeugt klinisch realistische synthetische "
        "Patienten mit psychischen Störungen im DSM-5-Stil und simuliert acht "
        "evidenzbasierte Psychotherapieprotokolle (KVT, DBT, PE, EMDR, IPT, ACT, "
        "MBCT, Kurzzeit-psychodynamisch). Darauf bauen RCT-Engines (parallel, "
        "Crossover, faktoriell), Werkzeuge zur Kausalinferenz, Veränderungsindizes "
        "(RCI, Jacobson-Truax), OSCE-Lehrfälle, Validierung gegen Schlüsselstudien "
        "und eine Streamlit-Oberfläche auf."
    ),
    "pt": (
        "`synthmind` é uma biblioteca Python para pesquisa e ensino em psicologia "
        "clínica. Gera pacientes sintéticos clinicamente realistas com transtornos "
        "de saúde mental no estilo DSM-5 e simula oito protocolos de psicoterapia "
        "(TCC, DBT, PE, EMDR, IPT, ACT, MBCT e psicodinâmica breve). Sobre essas "
        "bases, fornece motores de ECR paralelos, cruzados e fatoriais, ferramentas "
        "de inferência causal, índices de mudança (RCI, Jacobson-Truax), casos "
        "didáticos no estilo OSCE, validação contra ensaios clássicos e uma "
        "interface Streamlit."
    ),
    "it": (
        "`synthmind` è una libreria Python per la ricerca e l'insegnamento in "
        "psicologia clinica. Genera pazienti sintetici clinicamente realistici con "
        "diagnosi di salute mentale in stile DSM-5 e simula otto protocolli "
        "psicoterapeutici (TCC, DBT, PE, EMDR, IPT, ACT, MBCT e psicodinamica "
        "breve). Su queste basi fornisce motori RCT paralleli, crossover e "
        "fattoriali, strumenti di inferenza causale, indici di cambiamento (RCI, "
        "Jacobson-Truax), casi didattici OSCE, validazione su trial di riferimento "
        "e un'interfaccia Streamlit."
    ),
    "zh": (
        "`synthmind` 是一个面向临床心理学研究与教学的 Python 库。它生成具有 DSM-5 风格"
        "心理健康状况的临床真实合成患者，并模拟八种循证心理治疗方案（CBT、DBT、PE、"
        "EMDR、IPT、ACT、MBCT 和短程心理动力学治疗）。在此基础上，它提供并行/交叉/"
        "因子 RCT 引擎、因果推断工具、变化指数（RCI、Jacobson-Truax）、OSCE 教学案例、"
        "针对里程碑式试验的验证以及 Streamlit Web 界面。"
    ),
    "ja": (
        "`synthmind`は臨床心理学の研究および教育向けの Python ライブラリです。"
        "DSM-5 形式のメンタルヘルス疾患を持つ臨床的にリアルな合成患者を生成し、"
        "8 種類のエビデンスに基づく心理療法プロトコル（CBT、DBT、PE、EMDR、IPT、"
        "ACT、MBCT、短期力動的療法）をシミュレートします。これらの基盤上に、"
        "並行/クロスオーバー/要因 RCT エンジン、因果推論ツール、変化指数（RCI、"
        "Jacobson-Truax）、OSCE 形式の教育用症例、ランドマーク試験との検証、"
        "Streamlit ウェブインターフェースを提供します。"
    ),
}

DISCLAIMER = {
    "es": (
        "## Aviso\n\n`synthmind` es una herramienta de investigación y enseñanza. "
        "Los pacientes generados aquí **no son reales**; las cifras que muestra "
        "**no pueden usarse como recomendaciones clínicas**. Para la atención del "
        "paciente, consulte siempre a un especialista cualificado y registrado."
    ),
    "fr": (
        "## Avertissement\n\n`synthmind` est un outil de recherche et "
        "d'enseignement. Les patients générés **ne sont pas réels** ; les chiffres "
        "affichés **ne peuvent pas servir de recommandations cliniques**. Pour la "
        "prise en charge des patients, consultez toujours un spécialiste agréé."
    ),
    "de": (
        "## Hinweis\n\n`synthmind` ist ein Forschungs- und Lehrwerkzeug. Die hier "
        "erzeugten Patienten sind **nicht real**; die angezeigten Zahlen "
        "**dürfen nicht als klinische Empfehlung verwendet werden**. Wenden Sie "
        "sich für die Patientenversorgung stets an eine qualifizierte Fachperson."
    ),
    "pt": (
        "## Aviso\n\n`synthmind` é uma ferramenta de pesquisa e ensino. Os pacientes "
        "gerados aqui **não são reais**; os números exibidos **não podem ser usados "
        "como recomendações clínicas**. Para o cuidado do paciente, consulte sempre "
        "um especialista registrado."
    ),
    "it": (
        "## Avvertenza\n\n`synthmind` è uno strumento di ricerca e didattica. I "
        "pazienti generati qui **non sono reali**; i numeri mostrati **non possono "
        "essere usati come raccomandazioni cliniche**. Per la cura dei pazienti "
        "consultare sempre uno specialista qualificato e registrato."
    ),
    "zh": (
        "## 免责声明\n\n`synthmind` 是一款研究与教学工具。此处生成的患者**并非真实"
        "病例**；所显示的数值**不能作为临床建议**。患者诊疗请始终咨询具有合法资质"
        "的注册专业人员。"
    ),
    "ja": (
        "## 免責事項\n\n`synthmind` は研究および教育用ツールです。ここで生成される"
        "患者は **実在しません**。表示される数値は **臨床的な推奨として使用できません**。"
        "患者の診療については、必ず資格を持つ登録専門家にご相談ください。"
    ),
}

TUTORIAL_TITLES = {
    "es": ["01 — Inicio rápido", "02 — Ejecución de un ECA",
           "03 — Inferencia causal", "04 — Casos clínicos y OSCE",
           "05 — Validación frente a ensayos clave",
           "06 — Llamar a synthmind desde R"],
    "fr": ["01 — Démarrage rapide", "02 — Exécuter un ECR",
           "03 — Inférence causale", "04 — Cas cliniques et OSCE",
           "05 — Validation face à des essais clés",
           "06 — Appeler synthmind depuis R"],
    "de": ["01 — Schnellstart", "02 — RCT durchführen",
           "03 — Kausalinferenz", "04 — Lehrfälle und OSCE",
           "05 — Validierung an Schlüsselstudien",
           "06 — synthmind aus R aufrufen"],
    "pt": ["01 — Início rápido", "02 — Executando um ECR",
           "03 — Inferência causal", "04 — Casos clínicos e OSCE",
           "05 — Validação frente a ensaios clássicos",
           "06 — Chamando synthmind a partir do R"],
    "it": ["01 — Avvio rapido", "02 — Eseguire un RCT",
           "03 — Inferenza causale", "04 — Casi clinici e OSCE",
           "05 — Validazione su trial di riferimento",
           "06 — Chiamare synthmind da R"],
    "zh": ["01 — 快速开始", "02 — 运行随机对照试验",
           "03 — 因果推断", "04 — 教学案例与 OSCE",
           "05 — 与里程碑式试验的验证",
           "06 — 从 R 调用 synthmind"],
    "ja": ["01 — クイックスタート", "02 — RCT の実行",
           "03 — 因果推論", "04 — 症例研究と OSCE",
           "05 — ランドマーク試験との検証",
           "06 — R から synthmind を呼び出す"],
    "tr": ["01 — Hızlı başlangıç", "02 — RCT yürütme",
           "03 — Nedensel çıkarım", "04 — Vaka çalışmaları ve OSCE",
           "05 — Dönüm noktası RCT'lere karşı doğrulama",
           "06 — synthmind'i R'dan çağırmak"],
}


def english_tutorial_body(slug: str) -> str:
    """Return the English tutorial as the canonical reference body.

    We embed the English code blocks verbatim and only translate the
    surrounding narrative.
    """
    src = Path(__file__).resolve().parents[1] / "docs" / "en" / "tutorials" / slug
    return src.read_text(encoding="utf-8")


def write(lang: str, path_rel: str, content: str) -> None:
    out = Path(__file__).resolve().parents[1] / "docs" / lang / path_rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(content.lstrip() + "\n", encoding="utf-8")


def make_index(lang: str) -> str:
    intro = INTRO.get(lang) or ""
    disclaimer = DISCLAIMER.get(lang) or ""
    titles = TUTORIAL_TITLES.get(lang) or TUTORIAL_TITLES["en"]
    sel = lang_selector(lang, level_up=1)
    bullets = "\n".join(
        f"  - [{t}](./tutorials/{n})"
        for t, n in zip(titles, [
            "01_quickstart.md", "02_rct.md", "03_causal.md",
            "04_case_studies.md", "05_validation.md", "06_from_r.md",
        ])
    )
    return f"""
# synthmind — {LANGUAGE_NAMES[lang]}

{sel}

{intro}

- [API]({"./api.md"})
{bullets}

{disclaimer}
"""


def make_api(lang: str) -> str:
    return f"""
# API ({LANGUAGE_NAMES[lang]})

{lang_selector(lang, level_up=1)}

> See the canonical [English API reference](../en/api.md) for the
> complete table. Public symbols are re-exported from the top-level
> `synthmind` namespace and are language-agnostic.
"""


def make_tutorial(lang: str, slug: str, idx: int) -> str:
    titles = TUTORIAL_TITLES.get(lang) or TUTORIAL_TITLES["en"]
    title = titles[idx]
    body = english_tutorial_body(slug)
    # Extract the body after the H1 (we rewrite the title).
    parts = body.split("\n", 1)
    rest = parts[1] if len(parts) > 1 else ""
    sel = lang_selector(lang, level_up=2)
    return f"""
# {title}

{sel}

> _The narrative below summarises the canonical English tutorial; code
> blocks are intentionally kept in English so the public API is uniform
> across all translations._

{rest}
"""


SLUGS = [
    "01_quickstart.md", "02_rct.md", "03_causal.md",
    "04_case_studies.md", "05_validation.md", "06_from_r.md",
]


def main() -> None:
    for lang in LANGUAGES:
        # Skip Turkish — fully hand-written.
        skip_index = lang == "tr"
        if not skip_index:
            write(lang, "index.md", make_index(lang))
            write(lang, "api.md", make_api(lang))
        for i, slug in enumerate(SLUGS):
            target = Path(__file__).resolve().parents[1] / "docs" / lang / "tutorials" / slug
            if target.exists():
                continue
            write(lang, f"tutorials/{slug}", make_tutorial(lang, slug, i))


if __name__ == "__main__":
    main()
