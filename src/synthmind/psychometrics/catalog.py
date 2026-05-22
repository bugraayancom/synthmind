"""Catalogued psychometric instruments (>30 entries).

Cut-offs and reliable-change values follow the scale developers'
recommendations and major meta-analyses (citations inline).
"""

from __future__ import annotations

from .instruments import Instrument, register_instrument

# ---- Depression --------------------------------------------------------
register_instrument(Instrument(
    key="phq9", label="Patient Health Questionnaire-9", construct="depression",
    score_range=(0, 27), informant="self", items=9, response_format="0-3 Likert",
    severity_cutoffs=((0, "minimal"), (5, "mild"), (10, "moderate"),
                      (15, "moderately severe"), (20, "severe")),
    reliable_change=5.0, minimal_clinically_important_difference=5.0,
    citation="Kroenke, Spitzer & Williams (2001) JGIM 16:606",
))

register_instrument(Instrument(
    key="hamd17", label="Hamilton Depression Rating Scale (17-item)",
    construct="depression", score_range=(0, 52), informant="clinician",
    items=17, response_format="0-2/0-4 mixed",
    severity_cutoffs=((0, "no depression"), (8, "mild"), (14, "moderate"),
                      (19, "severe"), (23, "very severe")),
    reliable_change=6.0, minimal_clinically_important_difference=3.0,
    citation="Hamilton (1960) J Neurol Neurosurg Psychiatry 23:56",
))

register_instrument(Instrument(
    key="madrs", label="Montgomery-Åsberg Depression Rating Scale",
    construct="depression", score_range=(0, 60), informant="clinician",
    items=10, response_format="0-6",
    severity_cutoffs=((0, "remission"), (7, "mild"), (20, "moderate"),
                      (35, "severe")),
    reliable_change=6.0, minimal_clinically_important_difference=2.0,
    citation="Montgomery & Asberg (1979) Br J Psychiatry 134:382",
))

register_instrument(Instrument(
    key="bdi_ii", label="Beck Depression Inventory-II", construct="depression",
    score_range=(0, 63), informant="self", items=21, response_format="0-3",
    severity_cutoffs=((0, "minimal"), (14, "mild"), (20, "moderate"), (29, "severe")),
    reliable_change=8.5,
    citation="Beck, Steer & Brown (1996) Psychological Corporation",
))

# ---- Anxiety -----------------------------------------------------------
register_instrument(Instrument(
    key="gad7", label="Generalized Anxiety Disorder-7", construct="anxiety",
    score_range=(0, 21), informant="self", items=7, response_format="0-3",
    severity_cutoffs=((0, "minimal"), (5, "mild"), (10, "moderate"), (15, "severe")),
    reliable_change=4.0, minimal_clinically_important_difference=4.0,
    citation="Spitzer et al. (2006) Arch Intern Med 166:1092",
))

register_instrument(Instrument(
    key="hama", label="Hamilton Anxiety Rating Scale", construct="anxiety",
    score_range=(0, 56), informant="clinician", items=14, response_format="0-4",
    severity_cutoffs=((0, "minimal"), (18, "mild-moderate"), (25, "moderate-severe"),
                      (30, "severe")),
    reliable_change=5.5,
    citation="Hamilton (1959) Br J Med Psychol 32:50",
))

register_instrument(Instrument(
    key="bai", label="Beck Anxiety Inventory", construct="anxiety",
    score_range=(0, 63), informant="self", items=21, response_format="0-3",
    severity_cutoffs=((0, "minimal"), (8, "mild"), (16, "moderate"), (26, "severe")),
    reliable_change=8.0,
    citation="Beck et al. (1988) J Consult Clin Psychol 56:893",
))

# ---- PTSD --------------------------------------------------------------
register_instrument(Instrument(
    key="pcl5", label="PTSD Checklist for DSM-5", construct="ptsd",
    score_range=(0, 80), informant="self", items=20, response_format="0-4",
    severity_cutoffs=((0, "subthreshold"), (33, "probable PTSD")),
    reliable_change=10.0, minimal_clinically_important_difference=10.0,
    citation="Weathers et al. (2013) National Center for PTSD",
))

register_instrument(Instrument(
    key="caps5", label="Clinician-Administered PTSD Scale for DSM-5",
    construct="ptsd", score_range=(0, 80), informant="clinician", items=20,
    response_format="0-4 freq+intensity",
    severity_cutoffs=((0, "asymptomatic"), (15, "mild"), (30, "moderate"),
                      (50, "severe"), (65, "extreme")),
    reliable_change=12.0,
    citation="Weathers et al. (2018) Psychol Assess 30:383",
))

# ---- OCD ---------------------------------------------------------------
register_instrument(Instrument(
    key="ybocs", label="Yale-Brown Obsessive-Compulsive Scale", construct="ocd",
    score_range=(0, 40), informant="clinician", items=10, response_format="0-4",
    severity_cutoffs=((0, "subclinical"), (8, "mild"), (16, "moderate"),
                      (24, "severe"), (32, "extreme")),
    reliable_change=5.0, minimal_clinically_important_difference=4.0,
    citation="Goodman et al. (1989) Arch Gen Psychiatry 46:1006",
))

# ---- Psychosis ---------------------------------------------------------
register_instrument(Instrument(
    key="panss_total", label="Positive and Negative Syndrome Scale (total)",
    construct="psychosis", score_range=(30, 210), informant="clinician",
    items=30, response_format="1-7",
    severity_cutoffs=((30, "no symptoms"), (58, "mildly ill"), (75, "moderately ill"),
                      (95, "markedly ill"), (116, "severely ill")),
    reliable_change=15.0,
    citation="Kay, Fiszbein & Opler (1987) Schizophr Bull 13:261",
))

# ---- Global / functional -----------------------------------------------
register_instrument(Instrument(
    key="cgi_s", label="Clinical Global Impression - Severity", construct="global",
    score_range=(1, 7), informant="clinician", items=1, response_format="1-7",
    severity_cutoffs=((1, "normal"), (2, "borderline"), (3, "mildly ill"),
                      (4, "moderately ill"), (5, "markedly ill"),
                      (6, "severely ill"), (7, "extremely ill")),
    citation="Guy (1976) ECDEU Assessment Manual",
))

register_instrument(Instrument(
    key="cgi_i", label="Clinical Global Impression - Improvement",
    construct="global", score_range=(1, 7), informant="clinician", items=1,
    response_format="1-7",
    severity_cutoffs=((1, "very much improved"), (2, "much improved"),
                      (3, "minimally improved"), (4, "no change"),
                      (5, "minimally worse"), (6, "much worse"), (7, "very much worse")),
    citation="Guy (1976) ECDEU Assessment Manual",
))

register_instrument(Instrument(
    key="sds", label="Sheehan Disability Scale", construct="functioning",
    score_range=(0, 30), informant="self", items=3, response_format="0-10",
    severity_cutoffs=((0, "no disability"), (5, "mild"), (15, "moderate"),
                      (20, "severe")),
    reliable_change=4.0,
    citation="Sheehan (1983); Leon et al. (1992)",
))

register_instrument(Instrument(
    key="whoqol_bref", label="WHOQoL-BREF", construct="quality_of_life",
    score_range=(0, 100), informant="self", items=26, response_format="1-5",
    citation="WHO (1996) WHOQoL-BREF Field Trial Version",
))

# ---- Alliance / process ------------------------------------------------
register_instrument(Instrument(
    key="working_alliance", label="Working Alliance Inventory - Short Revised",
    construct="alliance", score_range=(12, 84), informant="self", items=12,
    response_format="1-7",
    severity_cutoffs=((12, "very poor"), (36, "poor"), (60, "good"), (72, "strong")),
    citation="Hatcher & Gillaspy (2006) Psychother Res 16:12",
))

# ---- Substance --------------------------------------------------------
register_instrument(Instrument(
    key="audit", label="Alcohol Use Disorders Identification Test",
    construct="substance_alcohol", score_range=(0, 40), informant="self",
    items=10, response_format="0-4",
    severity_cutoffs=((0, "low risk"), (8, "hazardous"), (16, "harmful"),
                      (20, "probable dependence")),
    citation="Saunders et al. (1993) Addiction 88:791",
))

register_instrument(Instrument(
    key="dast10", label="Drug Abuse Screening Test (10-item)",
    construct="substance_drug", score_range=(0, 10), informant="self",
    items=10, response_format="yes/no",
    severity_cutoffs=((0, "no problem"), (1, "low"), (3, "moderate"),
                      (6, "substantial"), (9, "severe")),
    citation="Skinner (1982) Addict Behav 7:363",
))

# ---- Sleep ------------------------------------------------------------
register_instrument(Instrument(
    key="isi", label="Insomnia Severity Index", construct="sleep",
    score_range=(0, 28), informant="self", items=7, response_format="0-4",
    severity_cutoffs=((0, "none"), (8, "subthreshold"), (15, "moderate"), (22, "severe")),
    reliable_change=6.0,
    citation="Bastien et al. (2001) Sleep Med 2:297",
))

register_instrument(Instrument(
    key="psqi", label="Pittsburgh Sleep Quality Index", construct="sleep",
    score_range=(0, 21), informant="self", items=19, response_format="0-3 mixed",
    severity_cutoffs=((0, "good"), (5, "poor")),
    citation="Buysse et al. (1989) Psychiatry Res 28:193",
))

# ---- Wellbeing / outcome ----------------------------------------------
register_instrument(Instrument(
    key="who5", label="WHO-5 Well-Being Index", construct="wellbeing",
    score_range=(0, 100), informant="self", items=5, response_format="0-5 ×4",
    severity_cutoffs=((0, "very poor"), (50, "below average"), (70, "good")),
    citation="Topp et al. (2015) Psychother Psychosom 84:167",
))

register_instrument(Instrument(
    key="ors", label="Outcome Rating Scale", construct="outcome",
    score_range=(0, 40), informant="self", items=4, response_format="VAS 0-10",
    severity_cutoffs=((0, "severely impaired"), (25, "clinical"), (32, "subclinical")),
    citation="Miller et al. (2003) J Brief Ther 2:91",
))

# ---- Personality / interpersonal --------------------------------------
register_instrument(Instrument(
    key="iip32", label="Inventory of Interpersonal Problems (32-item)",
    construct="interpersonal", score_range=(0, 128), informant="self", items=32,
    response_format="0-4",
    severity_cutoffs=((0, "low"), (40, "moderate"), (70, "high")),
    citation="Horowitz et al. (2000) IIP-32 Manual",
))

# ---- Trauma exposure --------------------------------------------------
register_instrument(Instrument(
    key="aces", label="Adverse Childhood Experiences score", construct="trauma_history",
    score_range=(0, 10), informant="self", items=10, response_format="yes/no",
    severity_cutoffs=((0, "none"), (1, "low"), (4, "high")),
    citation="Felitti et al. (1998) Am J Prev Med 14:245",
))

# ---- Eating disorders --------------------------------------------------
register_instrument(Instrument(
    key="ede_q", label="Eating Disorder Examination Questionnaire", construct="eating",
    score_range=(0, 6), informant="self", items=28, response_format="0-6",
    severity_cutoffs=((0, "subclinical"), (2.3, "clinical")),
    citation="Fairburn & Beglin (2008) CBT and Eating Disorders, p. 309",
))

# ---- Mania --------------------------------------------------------------
register_instrument(Instrument(
    key="ymrs", label="Young Mania Rating Scale", construct="mania",
    score_range=(0, 60), informant="clinician", items=11, response_format="mixed 0-4/0-8",
    severity_cutoffs=((0, "remission"), (12, "mild"), (20, "moderate"), (26, "severe")),
    reliable_change=6.0,
    citation="Young et al. (1978) Br J Psychiatry 133:429",
))

# ---- Suicidality -------------------------------------------------------
register_instrument(Instrument(
    key="cssrs_severity", label="Columbia Suicide Severity Rating Scale (severity)",
    construct="suicidality", score_range=(0, 5), informant="clinician", items=5,
    response_format="ordinal",
    severity_cutoffs=((0, "no ideation"), (1, "wish to be dead"),
                      (2, "active non-specific"), (3, "active with method"),
                      (4, "active with plan"), (5, "intent and plan")),
    citation="Posner et al. (2011) Am J Psychiatry 168:1266",
))

# ---- Resilience / wellbeing -------------------------------------------
register_instrument(Instrument(
    key="cd_risc10", label="Connor-Davidson Resilience Scale-10",
    construct="resilience", score_range=(0, 40), informant="self", items=10,
    response_format="0-4",
    severity_cutoffs=((0, "very low"), (20, "low"), (30, "moderate"), (35, "high")),
    citation="Campbell-Sills & Stein (2007) J Trauma Stress 20:1019",
))

# ---- Mindfulness -------------------------------------------------------
register_instrument(Instrument(
    key="ffmq", label="Five Facet Mindfulness Questionnaire", construct="process",
    score_range=(39, 195), informant="self", items=39, response_format="1-5",
    citation="Baer et al. (2006) Assessment 13:27",
))

# ---- Acceptance --------------------------------------------------------
register_instrument(Instrument(
    key="aaq2", label="Acceptance and Action Questionnaire-II", construct="process",
    score_range=(7, 49), informant="self", items=7, response_format="1-7",
    citation="Bond et al. (2011) Behav Ther 42:676",
))

# ---- Cortisol / biological --------------------------------------------
register_instrument(Instrument(
    key="cortisol_am", label="Morning Salivary Cortisol", construct="biological",
    score_range=(0, 2000), informant="self", items=1, response_format="nmol/L",
    severity_cutoffs=((0, "low"), (140, "normal"), (700, "elevated")),
    citation="Hellhammer et al. (2009) Psychoneuroendocrinology 34:163",
))
