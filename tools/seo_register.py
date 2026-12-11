#!/usr/bin/env python3
"""Register and write SEO pages, then refresh chrome, sitemap and llms files."""
import json
import re
from pathlib import Path
import html
from build_seo import (
    ORIGIN, ROOT, T, words, write_page, review, clinical_extra, ifu_body,
    header, footer, quick_quote, NAV_LANGS, NAV_MARKETS, NAV_SERVICES,
)

HOME = "Home", ""


def C(*pairs):
    return [("Home", ""), *pairs]


def lang_page(path, title, meta, h1, lede, sections, faqs, rel):
    body = review("medical document") + sections
    write_page(path, T(title), meta, h1, lede, body, faqs, rel, C((h1, path)))


def main():
    # IFU
    write_page(
        "ifu-translation/",
        T("IFU Translation for Medical Devices"),
        "IFU and DFU translation for medical devices: full translation plus independent review by clinically experienced linguists, aligned with ISO 17100.",
        "IFU translation for medical devices",
        "Instructions for use and directions for use are translated in full by a native medical linguist with a clinical background and at least five years' specialist experience, then independently reviewed, in a workflow aligned with ISO 17100.",
        ifu_body(),
        [
            ("What is IFU translation?", "IFU translation is the translation of the instructions for use, and directions for use, that accompany a medical device, so users receive exact safety and operating information in the language of each market."),
            ("Which languages does an IFU need under EU MDR?", "The official language or languages determined by each Member State where the device is made available. Requirements differ by country and sometimes by whether the user is a professional or a lay person. Confirm the current national rule before release."),
            ("Is English acceptable for a professional-use device?", "In some Member States, for some professional-use devices, yes. Not in all. Check the national rule before relying on English."),
            ("Can one Spanish or Portuguese IFU serve Europe and Latin America?", "Usually not without a country review. European Spanish and European Portuguese are not automatically right for Mexico, Argentina, Colombia or Brazil."),
            ("Who translates and who reviews?", "A native medical linguist with a clinical background and at least five years' specialist experience translates the IFU. A second linguist reviews it against the source. The workflow is aligned with ISO 17100."),
            ("Can you work under an NDA?", "Yes. Files are shared only with the team on the project. Do not send confidential files through the quote form."),
        ],
        [
            ("medical-device-translation/", "Medical device translation"),
            ("insights/eu-mdr-ivdr-ifu-labelling-translation/", "IFUs under EU MDR and IVDR"),
            ("spanish-medical-translation/", "Spanish medical translation"),
            ("portuguese-medical-translation/", "Portuguese medical translation"),
            ("quality-compliance/", "Quality and the ISO 17100-aligned workflow"),
        ],
        C(("Services", "#services"), ("IFU translation", "ifu-translation/")),
    )

    write_page(
        "clinical-trial-translation-latin-america/",
        T("Clinical Trial Translation for Latin America"),
        "Clinical trial translation for Latin America: country-specific Spanish and Brazilian Portuguese for protocols and consent forms, independently reviewed.",
        "Clinical trial translation for Latin America",
        "Latin America is not one language. Every trial document is translated in full by a native medical linguist for the country of the site or the filing, with a clinical background and at least five years' specialist experience, then independently reviewed, in a workflow aligned with ISO 17100.",
        """
<h2>A region, not a single Spanish</h2>
<p>Sponsors often ask for Latin American Spanish as if it were one target. For patient-facing consent and for ethics files it is not. Mexico, Argentina, Colombia, Chile and Peru each have their own usage, and Brazil is Brazilian Portuguese. The country is chosen before translation starts. A generic neutral text is used only when you have asked for it and the document is not patient-facing.</p>
<p>This page is about trial documents: protocols and amendments, informed consent, Investigator's Brochures, questionnaires and the correspondence ethics committees read. Registration dossiers, SmPCs, leaflets and periodic safety reports live on <a href="../regulatory-translation-latin-america/">regulatory translation for Latin America</a>. The two pages link to each other because a programme often needs both, and they are not the same job.</p>
<h2>Country by country</h2>
<p><a href="../brazil-medical-translation/">Brazil (ANVISA)</a> needs Brazilian Portuguese. Consent forms are read by patients, so the language has to be Brazilian, not a European Portuguese text with a few substitutions. Ethics review sits alongside the authority filing. Confirm the current pathway with your regulatory affairs team. We do not publish resolution numbers here as if they were a checklist.</p>
<p><a href="../mexico-medical-translation/">Mexico (COFEPRIS)</a> needs Mexican Spanish. Iberian phrasing in a consent form is a common reason a reviewer sends a file back. The linguist is a native of that variety and works only into their mother tongue.</p>
<p><a href="../argentina-medical-translation/">Argentina (ANMAT)</a> uses Argentine Spanish. Everyday speech often uses voseo. A consent form does not automatically take voseo. That choice is made with the sponsor and the linguist for the document in front of them, not by a house rule applied to every file.</p>
<p><a href="../colombia-medical-translation/">Colombia (INVIMA)</a>, <a href="../chile-medical-translation/">Chile (ISP)</a> and <a href="../peru-medical-translation/">Peru (DIGEMID)</a> each have their own Spanish. Short sections for Ecuador, Paraguay and Uruguay stay on the <a href="../latin-american-spanish-medical-translation/">Latin American Spanish</a> page until there is a reason to give them their own URLs. We will not publish thin country pages to fill a map.</p>
<h2>Documents a typical study moves</h2>
<ul>
<li>Protocols, synopses and amendments</li>
<li>Informed consent and patient information</li>
<li>Investigator's Brochures</li>
<li>Questionnaires and clinical outcome assessments</li>
<li>Ethics correspondence and site materials</li>
</ul>
<p>Amendments are translated against the previous approved translation so unchanged sentences stay identical. That practice is described in <a href="../insights/multi-country-icf-protocol-amendment-translation/">managing multi-country ICF and protocol updates</a>. Confirm it is the workflow you want on your account before the first amendment.</p>
""" + review("Latin American trial document") + """
<h2>One project team</h2>
<p>A programme that recruits in three countries should not be three unrelated vendors. Latin Link assigns the native linguists, keeps one glossary per country, and has the project manager reconcile terms that must match across the protocol and the consent form. Back-translation and reconciliation, when you ask for them, follow the approach in <a href="../insights/back-translation-reconciliation-patient-facing-clinical-materials/">back-translation for patient-facing materials</a>.</p>
<p class="note-flag">Needs linguist input before this page is treated as final: six terminology examples per country, and a checked date on each regulator pathway.</p>
""",
        [
            ("Is Latin American Spanish one language for a multi-country study?", "No. The target country is chosen first. Mexico, Argentina and Colombia are not given one shared consent form unless you have explicitly asked for a neutral version and the text is not patient-facing."),
            ("Where does Brazil sit?", "Brazil is Brazilian Portuguese, handled with the Brazil page and the Brazilian Portuguese language page, not as a dialect of Spanish."),
            ("How are amendments handled?", "They are translated against the previous approved translation so unchanged text stays put. Confirm that versioning rule for your account at kickoff."),
            ("Do you state rates?", "No. The quote is scoped to the files, languages and deadline."),
        ],
        [
            ("clinical-trial-translation/", "Clinical trial translation"),
            ("regulatory-translation-latin-america/", "Regulatory translation for Latin America"),
            ("latin-american-spanish-medical-translation/", "Latin American Spanish"),
            ("insights/latam-clinical-trial-regulatory-translation-pitfalls/", "LatAm translation pitfalls"),
        ],
        C(("Clinical trials, Latin America", "clinical-trial-translation-latin-america/")),
    )

    # Language pages
    lang_specs = [
        ("spanish-medical-translation/", "Spanish Medical Translation: Spain & LatAm",
         "Spanish medical translation for Spain and Latin America: clinical, regulatory and device documents, independently reviewed by native specialists.",
         "Spanish medical translation for Spain and Latin America",
         "Every Spanish medical and clinical document is translated in full by a native Spanish medical linguist with a clinical background and at least five years' specialist experience, then independently reviewed, in a workflow aligned with ISO 17100.",
         """
<h2>Spain and Latin America are different assignments</h2>
<p>Spanish for Spain is the language of Spanish sites, Spanish ethics committees and the Spanish Agency of Medicines and Medical Devices (AEMPS). Latin American Spanish is localised for the country of the site or the filing. A consent form written for Madrid is not handed to a site in Mexico or Buenos Aires without a country review. The <a href="../latin-american-spanish-medical-translation/">Latin American Spanish page</a> is the hub for that work, and the country pages name the authority: Mexico (COFEPRIS), Argentina (ANMAT), Colombia (INVIMA), Chile (ISP) and Peru (DIGEMID).</p>
<h2>What we translate into and out of Spanish</h2>
<p>Clinical protocols, informed consent, Investigator's Brochures and patient questionnaires sit with <a href="../clinical-trial-translation/">clinical trial translation</a>. SmPCs, leaflets and labelling for the region sit with <a href="../regulatory-translation-latin-america/">regulatory translation</a>. Device IFUs sit with <a href="../ifu-translation/">IFU translation</a>. Manuscripts into English, when the source is Spanish, sit with <a href="../medical-translation-into-english/">translation into English</a>. One project manager can hold the Spanish and the Portuguese arms of the same study so terminology does not drift between the two.</p>
<h2>Neutral Spanish</h2>
<p>A neutral variety can be right for some professional documents when you ask for it. It is a poor default for patient-facing consent, where the reader is not a regulator and the local form of address matters. We will say so at quoting stage rather than silently pick a generic Spanish.</p>
"""),
        ("latin-american-spanish-medical-translation/", "Latin American Spanish Medical Translation",
         "Latin American Spanish medical translation localised by country for Mexico, Argentina, Colombia, Chile and Peru, with independent review.",
         "Latin American Spanish medical translation, country by country",
         "Spanish is not one language across Latin America. Every document is translated in full by a native medical linguist for the country where you are filing or recruiting, then independently reviewed, in a workflow aligned with ISO 17100.",
         """
<h2>The countries with their own pages</h2>
<p>Mexico, Argentina, Colombia, Chile and Peru each have a market page because those authorities are already part of the work Latin Link describes: COFEPRIS, ANMAT, INVIMA, ISP and DIGEMID. Brazil is not on this page. Brazil is <a href="../brazilian-portuguese-clinical-translation/">Brazilian Portuguese</a>. Ecuador, Paraguay and Uruguay are mentioned here only. They do not have their own URLs until there is a real brief and a linguist who can supply country-specific examples. Publishing an empty country page would repeat the thin pages this site is trying not to recreate.</p>
<h2>What changes between countries</h2>
<p>The change is not a swapped greeting. Patient-facing text, especially consent, has to read as the Spanish of that country. Professional documents can sit closer together, and some sponsors ask for one regional Spanish for investigator-only materials. That request is explicit. It is not the default for a consent form. Country glossaries are kept separate so a term locked for Mexico is not silently reused in Argentina.</p>
<p>Each country page links back here. This page links onward to <a href="../clinical-trial-translation-latin-america/">clinical trial translation for Latin America</a> when the job is a study, and to <a href="../regulatory-translation-latin-america/">regulatory translation</a> when the job is a dossier or a label. Those are different searches and different documents.</p>
"""),
        ("portuguese-medical-translation/", "Medical Portuguese: Brazil and Portugal",
         "Brazilian and European Portuguese medical translation by native linguists with clinical backgrounds, with independent review on every document.",
         "Portuguese medical translation, European and Brazilian",
         "Brazilian Portuguese and European Portuguese are two target languages, each with its own native team. Every document is translated in full, then independently reviewed, in a workflow aligned with ISO 17100.",
         """
<h2>Two teams, on purpose</h2>
<p>A consent form for a site in Brazil is not a find-and-replace of a Portuguese text from Lisbon, and the reverse is just as wrong. Patients notice. Reviewers notice. Latin Link assigns a native linguist for the variety you name at kickoff. Portugal and Lusophone Africa are discussed as European Portuguese work when that is the variety required. Brazil is <a href="../brazilian-portuguese-clinical-translation/">Brazilian Portuguese</a> and <a href="../brazil-medical-translation/">the Brazil market page</a>.</p>
<h2>What we will and will not claim about European submissions</h2>
<p>European Portuguese medical translation covers the documents you use with Portuguese authorities and with European procedures: product information, clinical documents and device text. Naming a specific template family, a terminology database or an electronic-submission skill as something Latin Link always delivers would be a claim that still needs confirmation. Until that confirmation, we describe the work as translation and independent review of the files you send, by native European Portuguese medical linguists. We do not badge the page with unconfirmed process names.</p>
<p class="note-flag">Needs confirmation before any stronger European Portuguese regulatory wording is added: whether QRD templates, EDQM standard terms and eCTD publishing are in scope.</p>
"""),
        ("brazilian-portuguese-clinical-translation/", "Brazilian Portuguese Clinical Translation",
         "Brazilian Portuguese clinical and medical translation for ANVISA and ethics review: protocols, consent forms and patient materials, independently reviewed.",
         "Brazilian Portuguese clinical and medical translation",
         "Brazilian reviewers and patients read Brazilian Portuguese, not European Portuguese and not a word-for-word English consent form. Every document is translated in full by a native medical linguist with a clinical background and at least five years' specialist experience, then independently reviewed, in a workflow aligned with ISO 17100.",
         """
<h2>The language page, not the market page</h2>
<p>This page is about the language: readability, the difference from European Portuguese, and the documents patients and investigators actually read. The market page, <a href="../brazil-medical-translation/">medical translation for Brazil</a>, is where ANVISA and the ethics pathway are discussed. They link to each other so a reader searching for the language and a reader searching for the authority do not land on the same thin text.</p>
<h2>Documents</h2>
<p>Protocols, Investigator's Brochures, consent forms (often called TCLE in Brazilian materials), questionnaires and safety narratives are the usual set. The consent form has to be plain enough for a patient. A literal rendering of an English legal paragraph fails that test even when every word is Portuguese. The linguist writes Brazilian Portuguese. A second linguist reads it against the source so meaning is not traded away for fluency.</p>
<h2>Sworn translation</h2>
<p>Professional translation for a trial or a dossier is not the same thing as sworn translation. This page describes professional translation and independent review. It does not offer sworn or juramentada translation. If a filing needs that status, say so in the brief and we will tell you whether it can be arranged. Until that is confirmed, it is not a service listed here.</p>
<p class="note-flag">Needs confirmation: whether sworn translation can be arranged, and six side-by-side term examples from a Brazilian linguist.</p>
"""),
        ("medical-translation-into-english/", "Medical Translation into English",
         "Medical translation into English by native linguists with clinical backgrounds: publications, regulatory and clinical documents, independently reviewed.",
         "Medical translation into English",
         "English is a core target language for publications, regulatory files and clinical documents. Every document is translated into English in full by a native English medical linguist with a clinical background and at least five years' specialist experience, then independently reviewed, in a workflow aligned with ISO 17100.",
         """
<h2>Native English for the target</h2>
<p>The site's volume of English is large: more than 12 million English words a year. Source languages include Spanish, Portuguese, French, Italian and other European and Asian languages as the project needs. The linguist translates only into English and only in a field they know. A second linguist reviews against the source. Journal manuscripts are also described on <a href="../medical-communications-translation/">publication translation</a>. We do not promise that a journal will accept a paper.</p>
<h2>Which English</h2>
<p>UK, US and international English are different style choices. The choice is set at kickoff from your guide or from the journal or authority you are filing to. We do not assume one global English. If you have no guide, we ask before the translation starts rather than guessing in the file.</p>
<p class="note-flag">Needs confirmation: the default when a client does not specify UK or US English.</p>
"""),
        ("french-medical-translation/", "French Medical Translation for Life Sciences",
         "French medical and clinical translation by native linguists with clinical backgrounds, for trial, regulatory and device documents, independently reviewed.",
         "French medical translation",
         "French medical and clinical documents are translated in full by a native French medical linguist with a clinical background and at least five years' specialist experience, then independently reviewed, in a workflow aligned with ISO 17100.",
         """
<h2>Where French is asked for</h2>
<p>France, Belgium, Switzerland and Canada come up on live projects, and they are not automatically the same French. The variety is named in the brief. Device IFUs, trial documents and regulatory text can all need French alongside Spanish and Portuguese in one programme. One project manager holds the languages so the glossary matches.</p>
<p>We do not describe a French authority process on this page beyond the general point that national language rules differ and must be confirmed for the market. A sentence that named a specific agency procedure would need a check against that agency's own text and a confirmation that the work is in scope.</p>
<p class="note-flag">Needs confirmation before any ANSM or Canadian French regulatory procedure is described as a Latin Link service.</p>
"""),
        ("italian-medical-translation/", "Italian Medical Translation for Life Sciences",
         "Italian medical and clinical translation by native linguists with clinical backgrounds, for trial, regulatory and device documents, independently reviewed.",
         "Italian medical translation",
         "Italian medical and clinical documents are translated in full by a native Italian medical linguist with a clinical background and at least five years' specialist experience, then independently reviewed, in a workflow aligned with ISO 17100.",
         """
<h2>Italian as part of a multi-language file</h2>
<p>Italian often travels with French, Spanish and Portuguese in a European IFU or a trial set. The linguist is native and works only into Italian, in a field they know. The second review is against the source, not a bilingual polish with no source check. National language expectations for a device or a trial are confirmed for Italy before the language list is locked. This page does not set out an agency filing recipe.</p>
<p class="note-flag">Needs confirmation before any AIFA or ethics-committee procedure is described as part of the service.</p>
"""),
        ("european-asian-medical-translation/", "European & Asian Medical Translation",
         "European and Asian languages for medical and clinical translation, run by one project team with the same translation and independent review workflow.",
         "European and Asian languages for medical and clinical translation",
         "German, Dutch, Polish, Swedish and other European languages, and Japanese, Chinese, Korean and other Asian languages, are taken on when a project needs them. Each language is translated in full by a native linguist and independently reviewed, in a workflow aligned with ISO 17100.",
         """
<h2>Coverage without a claim to every pair</h2>
<p>Latin Link does not claim every language pair in the world. The strongest medical teams are English, Spanish and Portuguese, with strong French and Italian. Other European and Asian languages are staffed for the project in front of us, with the same rule: native into the mother tongue, clinical or scientific experience, five or more years, and a second review. One project manager coordinates the set so a multi-country IFU or protocol does not splinter into unrelated glossaries.</p>
<p>This page replaces the idea of a short European list with no depth. If a language is not one we should take, we say so at quote stage.</p>
"""),
    ]
    for path, title, meta, h1, lede, sections in lang_specs:
        lang_page(
            path, title, meta, h1, lede, sections,
            [
                ("Who translates?", "A native linguist for that language, with a clinical background and at least five years' specialist experience, translating only into their mother tongue."),
                ("Who reviews?", "A second qualified linguist reviews the translation against the source. The workflow is aligned with ISO 17100."),
                ("Can urgent updates be handled?", "Same-day work is possible when the deadline is agreed up front. Tell us the date in the quote."),
                ("How do I start?", "Email projects@latinlink.com or use the quote box. Do not attach confidential files to the form."),
            ],
            [
                ("languages-regulatory-markets/", "Languages hub"),
                ("clinical-trial-translation/", "Clinical trial translation"),
                ("ifu-translation/", "IFU translation"),
            ],
        )

    countries = [
        ("brazil-medical-translation/", "Brazil", "ANVISA", "Brazilian Portuguese",
         "Patients in Brazil read Brazilian Portuguese. A European Portuguese consent form is the wrong document even when the medical facts are right. Ethics review sits beside the authority filing. Confirm the current route with your regulatory team. We will not cite resolution numbers on this page until they have been checked against ANVISA's own text.",
         [("Do you translate consent forms for Brazilian patients?", "Yes. They are written in Brazilian Portuguese so a patient can read them, then reviewed against the source."),
          ("Is this the same as European Portuguese?", "No. The teams are separate. See the Portuguese language page for the distinction.")]),
        ("mexico-medical-translation/", "Mexico", "COFEPRIS", "Mexican Spanish",
         "Mexican Spanish is not the Spanish of Spain. Consent forms and site materials that keep Iberian phrasing read as foreign to patients and are a known reason files are queried. The linguist is native in Mexican Spanish. Confirm COFEPRIS language expectations for your filing with your regulatory team. This page does not reproduce a filing checklist.",
         [("Will you reuse a Spanish (Spain) consent form?", "Not for patient-facing text. A country review is the default."),
          ("Which authority is named here?", "COFEPRIS. Ethics and biosafety committees may also be in scope. Confirm that list for your protocol.")]),
        ("argentina-medical-translation/", "Argentina", "ANMAT", "Argentine Spanish",
         "Argentine Spanish, including the Spanish of the River Plate, is its own target. Voseo is common in everyday speech. A consent form does not take voseo automatically. The linguist and the sponsor decide for that document. ANMAT is the authority named for product and trial work. Confirm the current clinical rules with your regulatory team rather than treating this page as the rule.",
         [("Do consent forms use voseo?", "Only when that choice is made for the document. It is not a blanket house style."),
          ("Who is the authority named here?", "ANMAT. Institutional ethics committees are part of many trials. Confirm the pathway for yours.")]),
        ("colombia-medical-translation/", "Colombia", "INVIMA", "Colombian Spanish",
         "Colombian Spanish is the target for patient materials and for files read in Colombia. INVIMA is the authority named on Latin Link's regulatory work for this market. Neighbouring varieties are not substituted in to save a day. Confirm current language expectations with your regulatory team. Terminology examples that only a Colombian linguist should sign are not invented on this page.",
         [("Is Colombian Spanish the same as Mexican Spanish?", "No. The assignment is country-specific."),
          ("Where are term examples?", "They will be added when a native linguist has approved them for publication. They are not filled with guesses.")]),
        ("chile-medical-translation/", "Chile", "ISP", "Chilean Spanish",
         "Chilean Spanish is its own target for consent forms and for files the Instituto de Salud Pública and ethics committees will read. Confirm the current language rule with your regulatory team. The page names ISP because that is the authority already cited in Latin Link's market list. It does not invent Chilean term pairs.",
         [("Which authority is named?", "ISP, Chile. Ethics committees are often involved. Confirm them for your study."),
          ("Can a regional Spanish be used?", "Only if you ask for it and the document is not patient-facing consent.")]),
        ("peru-medical-translation/", "Peru", "DIGEMID", "Peruvian Spanish",
         "Peruvian Spanish is the target when the site or the filing is in Peru. DIGEMID is the authority named for this market. Confirm current submission language with your regulatory team. As with the other country pages, terminology examples wait for a native linguist rather than being copied from a neighbour.",
         [("Is Peruvian Spanish covered by the Colombia page?", "No. Peru has its own page because the authority and the variety are not Colombia's."),
          ("How do I commission the work?", "Email projects@latinlink.com with the country list and the document types.")]),
    ]
    for path, name, reg, lang, note, extra_faq in countries:
        siblings = [p for p, n, *_ in countries if n != name][:2]
        body = f"""
<h2>What this page is</h2>
<p>Medical and clinical translation for {name} means {lang} for the documents patients, sites and reviewers in {name} will read, with {reg} in view when the file is a submission. Every document is translated in full by a native medical linguist with a clinical background and at least five years' specialist experience, then independently reviewed by a second linguist, in a workflow aligned with ISO 17100.</p>
<p>{note}</p>
<h2>Documents sponsors usually send</h2>
<p>The set is familiar, and the language requirement on each row should be confirmed for your product or protocol. We will not print a requirement we have not checked against {reg}'s own text.</p>
<ul>
<li>Protocol and amendments. Confirm the language {reg} and the ethics body expect.</li>
<li>Investigator's Brochure. Usually the investigator's language. Confirm.</li>
<li>Informed consent and patient information, in {lang}, readable by a patient.</li>
<li>Questionnaires and diaries, in {lang}.</li>
<li>Labelling, package text and IFUs when the product is supplied in {name}. See <a href="../ifu-translation/">IFU translation</a>.</li>
<li>Safety narratives and periodic reports when they are part of the same programme. Confirm which authority reads them.</li>
</ul>
<h2>Patient-facing text in {name}</h2>
<p>Consent forms in {name} are read by patients, not by translators. The {lang} has to be direct. A sentence that is faithful and unreadable fails the reader. The linguist is responsible for that balance. The reviewer checks that fluency has not changed the dose, the visit, the risk or the alternative. Examples of local terms, six or more, will be added only after a native linguist for {name} has approved them. Until then this page does not pretend to be a glossary.</p>
<h2>How a {name} project is staffed</h2>
<p>The project manager confirms the country, the documents and the deadline. A native {lang} medical linguist translates. A second linguist reviews against the source. The glossary for {name} is not the glossary for a neighbouring country. If the same study also runs elsewhere, the other countries are separate assignments under the same project manager. See <a href="../clinical-trial-translation-latin-america/">clinical trial translation for Latin America</a> and <a href="../regulatory-translation-latin-america/">regulatory translation for Latin America</a>.</p>
<p class="note-flag">Needs confirmation before this {name} page is treated as final: a checked date and a link to {reg}'s own language rule, plus six terminology examples from a native linguist.</p>
""" + review(f"{name} document")
        rel = [
            ("latin-american-spanish-medical-translation/" if name != "Brazil" else "brazilian-portuguese-clinical-translation/", "Language page"),
            ("clinical-trial-translation-latin-america/", "Latin America clinical trials"),
            ("regulatory-translation-latin-america/", "Latin America regulatory translation"),
        ]
        for sp, sn, *_rest in countries:
            if sn != name and len(rel) < 5:
                rel.append((sp, sn))
        write_page(
            path,
            T(f"Medical Translation for {name} ({reg})"),
            f"Medical and clinical translation for {name}: {reg} submissions and patient materials in {lang}, translated in full and independently reviewed.",
            f"Medical and clinical translation for {name}",
            f"Every medical and clinical document for {name} is translated in full into {lang} by a native medical linguist with a clinical background and at least five years' specialist experience, then independently reviewed, in a workflow aligned with ISO 17100. {reg} is the authority named for this market.",
            body,
            extra_faq + [
                ("Are rates listed?", "No. Quotes depend on the files, the language and the deadline."),
                ("Can the same file be reused in another country?", "Not by default. Each country is its own assignment."),
            ],
            rel,
            C((f"{name} ({reg})", path)),
        )

    # Sector pages
    write_page(
        "pharmaceutical-translation/",
        T("Pharmaceutical Translation: SmPCs & PILs"),
        "Pharmaceutical translation for regulatory, safety and medical teams: product information, labelling and pharmacovigilance, independently reviewed.",
        "Pharmaceutical translation for regulatory, safety and medical teams",
        "A wrong word in a leaflet or a safety report is a safety problem, not a style note. Every pharmaceutical document is translated in full by a native medical linguist with a clinical background and at least five years' specialist experience, then independently reviewed, in a workflow aligned with ISO 17100.",
        """
<h2>Product information</h2>
<p>Summaries of product characteristics, patient leaflets, package inserts, labelling and packaging text are the core. They must match each other. A term locked in the leaflet and a different term on the carton is a finding waiting to happen. Latin Link keeps one glossary for the product so the translator and the reviewer are looking at the same list.</p>
<p>Some clients work to a fixed heading structure for European product information. Whether that structure is something we apply as a standing service is not confirmed on this page. Until it is, we translate and review the source you supply, in the structure you supply.</p>
<p class="note-flag">Needs confirmation before QRD-style templates are named as a delivered capability.</p>
<h2>Safety documents</h2>
<p>Periodic safety reports, adverse-event narratives and case reports are already part of Latin Link's regulatory work, described on <a href="../regulatory-translation-latin-america/">regulatory translation for Latin America</a> when the market is in that region. This page is the industry page. It does not repeat that regulator table. If the safety document is for Europe or for a Latin American authority, say which, and the linguist is chosen for that language.</p>
<h2>Clinical materials and education</h2>
<p>Protocols and consent forms belong on <a href="../clinical-trial-translation/">clinical trial translation</a>. Medical education and slide decks, when they are translations of your approved text, can sit here or with <a href="../medical-communications-translation/">publications</a>. Original medical writing, as distinct from translation and language editing of text you wrote, is not offered on this page.</p>
<p class="note-flag">Needs confirmation: whether any original medical writing is in scope, or only translation and editing of supplied text.</p>
""" + review("pharmaceutical document"),
        [
            ("Do you translate SmPCs and PILs?", "Yes, as translation and independent review of the files you send."),
            ("Is original medical writing included?", "Not as a listed service. This page covers translation and review of supplied text."),
            ("Where do Latin American registrations sit?", "On the regulatory Latin America page, linked from here."),
        ],
        [("regulatory-translation-latin-america/", "Regulatory translation, Latin America"), ("clinical-trial-translation/", "Clinical trial translation")],
        C(("Pharmaceutical translation", "pharmaceutical-translation/")),
    )

    write_page(
        "life-sciences-translation/",
        T("Life Sciences Translation: Biotech, IVD"),
        "Life sciences translation for biotech, diagnostics and research teams, translated in full by native specialists and independently reviewed by a second linguist.",
        "Life sciences translation for biotech, diagnostics and research teams",
        "Biotech, diagnostics and research teams need translators who understand the science. Every life sciences document is translated in full by a native specialist with a scientific or clinical background and at least five years' specialist experience, then independently reviewed, in a workflow aligned with ISO 17100.",
        """
<h2>Who the work is for</h2>
<p>The homepage already names the groups: biotech sponsors, diagnostics companies, research sites, regulatory consultancies and publishers. This page is theirs. A diagnostic label is not a clinical protocol, and a research method is not a patient leaflet, but the rule is the same. The linguist stays inside a field they know. Scientific translators hold a master's degree or a PhD. That is a hiring rule already stated in the site summary, not a new claim.</p>
<h2>Documents</h2>
<p>Research protocols, laboratory and assay descriptions, IVD labelling and instructions for use, and ethics or grant submissions when you ask for them. Device IFUs that are also diagnostics are linked to <a href="../ifu-translation/">IFU translation</a> so this page does not try to own the IFU search. Therapy areas follow the list already published: oncology, cardiology, neurology and the others on the homepage. We do not add areas that are not already part of the work.</p>
<p class="note-flag">Needs confirmation: whether grant and ethics submissions for research institutions are in scope, or only sponsor and manufacturer documents.</p>
<h2>Tools</h2>
<p>Translation memories and glossaries are kept in the CAT tools the site already names, Trados and memoQ, or in the tool you require. The point of the memory is consistency between an assay description and the label that cites it.</p>
""" + review("life sciences document"),
        [
            ("Do scientific translators have research degrees?", "Scientific translators hold a master's degree or a PhD, and translate only in their field."),
            ("Is an IVD IFU handled here?", "The language team can translate it. The page that owns the IFU search is the IFU translation page."),
        ],
        [("ifu-translation/", "IFU translation"), ("pharmaceutical-translation/", "Pharmaceutical translation"), ("medical-device-translation/", "Medical device translation")],
        C(("Life sciences translation", "life-sciences-translation/")),
    )

    # Abbreviations article
    gloss = [
        ("CTA", "Clinical trial application or clinical trial authorisation, depending on the procedure. Ask which document the sponsor means."),
        ("ICF", "Informed consent form. Patient-facing. The language has to be readable, and the country variant matters."),
        ("IB", "Investigator's Brochure. The investigator-facing compilation of clinical and nonclinical data."),
        ("CSR", "Clinical study report."),
        ("CRF", "Case report form."),
        ("COA", "Clinical outcome assessment, including some questionnaires and diaries."),
        ("QoL", "Quality of life instrument."),
        ("IFU", "Instructions for use, the device text the user reads."),
        ("DFU", "Directions for use. Often used for the same job as an IFU. Confirm which file you mean."),
        ("eIFU", "Electronic instructions for use."),
        ("SmPC", "Summary of product characteristics."),
        ("PIL", "Patient information leaflet."),
        ("PSUR", "Periodic safety update report."),
        ("AE", "Adverse event."),
        ("SAE", "Serious adverse event."),
        ("PV", "Pharmacovigilance."),
        ("TEP", "Translate, edit, proof. A process description, not a promise about who holds which role on your account."),
        ("LQA", "Language quality assessment. A scored review. Not the same thing as the independent linguistic review Latin Link runs on every project."),
        ("MTPE", "Machine translation post-editing. Offered when you ask for it. It is not the default for patient-facing consent."),
        ("CAT", "Computer-assisted translation tool."),
        ("TM", "Translation memory."),
        ("ISO 17100", "The international standard for translation services. Latin Link's workflow is aligned with it. The site does not say certified."),
        ("NDA", "Non-disclosure agreement. Latin Link will work under yours."),
        ("ANVISA", "Brazil's health authority."),
        ("COFEPRIS", "Mexico's health authority."),
        ("INVIMA", "Colombia's health authority."),
        ("ANMAT", "Argentina's health authority."),
        ("ISP", "Chile's public health institute, the authority named for Chile on this site."),
        ("DIGEMID", "Peru's medicines authority."),
        ("AEMPS", "Spain's medicines agency."),
        ("MDR", "EU Medical Device Regulation 2017/745."),
        ("IVDR", "EU In Vitro Diagnostic Regulation 2017/746."),
        ("SSCP", "Summary of safety and clinical performance, for some devices."),
    ]
    items = "".join(f"<h3>{a}</h3><p>{b}</p>" for a, b in gloss)
    write_page(
        "news/translation-industry-abbreviations/",
        T("Translation Industry Abbreviations"),
        "A glossary of translation and medical abbreviations for buyers: ICF, IFU, CTA, MTPE, CAT, TM and the Latin American authorities named on this site.",
        "Translation and localisation abbreviations for buyers",
        "Buyers meet a thicket of short forms in scopes of work. This glossary says what Latin Link means by each one. It is written for clinical, regulatory and device teams, not as a general dictionary of the translation industry.",
        f"""
<p>The old public page that ranked for translator abbreviations was a general list. This one keeps that job and adds the medical and clinical short forms that show up in Latin Link's quotes. If a term is used differently by your SOP, your definition wins. Tell the project manager at kickoff.</p>
{items}
<h2>How to use the list</h2>
<p>Search the page for the short form in the scope you were sent. If the scope says TEP and you need to know whether that is the same as Latin Link's translator-plus-reviewer workflow, ask. Aligned with ISO 17100 means a qualified translator and a second linguist reviewing against the source. It does not mean a certificate hangs on the wall. MTPE is available when the document and the deadline suit it. It is not how consent forms are handled unless you have agreed that route.</p>
<p>For the work itself, start at <a href="../../clinical-trial-translation/">clinical trial translation</a>, <a href="../../ifu-translation/">IFU translation</a> or <a href="../../spanish-medical-translation/">Spanish medical translation</a>.</p>
""",
        [("Is this the old abbreviations page?", "It is the rebuilt glossary, at the news path the old article used, so a future redirect can point at one URL."),
         ("Do you define rates here?", "No. There are no rates on this site.")],
        [("clinical-trial-translation/", "Clinical trial translation"), ("ifu-translation/", "IFU translation"), ("insights/", "Insights")],
        [("Home", ""), ("Glossary", "news/translation-industry-abbreviations/")],
    )

    print("pages written")
    patch_existing()
    write_sitemap_and_llms()
    print("done")


def patch_existing():
    # Refresh header and footer on every html file, and bump asset versions.
    for path in ROOT.rglob("*.html"):
        if "tools" in path.parts:
            continue
        text = path.read_text()
        depth = len(path.relative_to(ROOT).parts) - 1
        root = "../" * depth
        text2, n1 = re.subn(r"<header class=\"hd\">.*?</header>", header(root), text, count=1, flags=re.S)
        text2, n2 = re.subn(r"<footer class=\"ft\">.*?</footer>", footer(root), text2, count=1, flags=re.S)
        text2 = text2.replace("site.css?v=20261210c", "site.css?v=20261211a")
        text2 = text2.replace("site.js?v=20261209a", "site.js?v=20261211a")
        if n1 != 1 or n2 != 1:
            print("chrome miss", path.relative_to(ROOT), n1, n2)
        path.write_text(text2)

    idx = ROOT / "index.html"
    t = idx.read_text()
    t = t.replace(
        "<title>Medical & Scientific Translation Specialists | Latin Link</title>",
        f"<title>{T('Spanish, Portuguese, English Medical & Clinical')}</title>",
    )
    t = t.replace(
        'content="Trusted specialists in medical, clinical trial and life-science translation. Native scientific linguists, two on every project. Spanish, Portuguese and more."',
        'content="Spanish, Portuguese and English medical and clinical translation. Full translation plus independent review by clinical linguists. Latin America and Europe."',
    )
    t = t.replace(
        '<h1 id="hero-h">Trusted specialists in <em>scientific &amp; medical</em> translation</h1>',
        '<h1 id="hero-h">Medical and clinical translation in Spanish, Portuguese and English</h1>',
    )
    old_sub = "Founded by linguists and scientists. Native specialists who translate only within their field, into Spanish, Portuguese, French, Italian and other European languages, and into English. Every project is reviewed by a second linguist."
    new_sub = "Every medical and clinical document is translated in full by a native medical linguist with a clinical background and at least five years' specialist experience, then independently reviewed by a second linguist, in a workflow aligned with ISO 17100. Our strongest teams work into Spanish (European and Latin American) and Portuguese (European and Brazilian) and into English, with strong French and Italian teams and coverage across European and Asian languages."
    if old_sub in t:
        t = t.replace(old_sub, new_sub)
    # logos -> placeholder
    t = re.sub(
        r'<section class="logos" id="clients".*?</section>',
        '''<section class="logos" id="clients" aria-labelledby="clients-h"><div class="wrap"><div class="logo-hold"><h2 id="clients-h">Client logos — awaiting confirmation</h2><p>This block is empty on purpose. No client mark is shown until Latin Link confirms which organisations are current clients and that permission exists to display each logo, including any past use of GSK, Pfizer, Alcon, Fresenius Kabi, Ipsen, ICON or The BMJ. Quintiles, Eye for Pharma and Innéov are not used.</p></div></div></section>''',
        t,
        count=1,
        flags=re.S,
    )
    if 'id="quick-quote"' not in t:
        t = t.replace(
            '<ul class="proof"',
            quick_quote("") + '\n   <ul class="proof"',
            1,
        )
    strip = '''<section class="sec" id="languages-home" aria-labelledby="lang-home-h"><div class="wrap"><h2 id="lang-home-h">Medical and clinical languages</h2><p class="lead">Spanish and Portuguese medical translation, into English, and the other languages a clinical or device file needs.</p><ul class="where">''' + "".join(f'<li><a href="{h}">{html.escape(l)}</a></li>' for h, l in NAV_LANGS) + '''</ul></div></section>
<section class="sec" id="markets-home" aria-labelledby="mkt-home-h"><div class="wrap"><h2 id="mkt-home-h">Latin America by country</h2><p>Medical and clinical translation for the markets whose authorities are already named in our work.</p><ul class="where">''' + "".join(f'<li><a href="{h}">{html.escape(l)}</a></li>' for h, l in NAV_MARKETS) + '''</ul></div></section>'''
    if 'id="languages-home"' not in t:
        t = t.replace('<section class="contact" id="quote"', strip + '\n<section class="contact" id="quote"', 1)
    # og titles
    t = t.replace("Medical & Scientific Translation Specialists | Latin Link", T("Spanish, Portuguese, English Medical & Clinical"))
    idx.write_text(t)

    replacements = {
        "clinical-trial-translation/index.html": [
            ("Clinical Trial Translation Services | Latin Link", T("Spanish & Portuguese Clinical Translation")),
            ("Clinical trial translation by scientifically qualified native linguists: protocols, ICFs, IBs, CSRs and QoL instruments, reviewed by a second linguist.",
             "Protocols, ICFs, IBs and CSRs translated in full, then independently reviewed by clinically experienced linguists. Spanish, Portuguese, French, Italian."),
            ("<h1 id=\"ph-h\">Clinical trial translation</h1>",
             "<h1 id=\"ph-h\">Clinical trial translation into Spanish, Portuguese and more</h1>"),
            ("We use expert translation teams for clinical trial documentation: native linguists with formal scientific qualifications and work experience in a pharmaceutical or clinical environment, who understand the strict deadlines of clinical trials.",
             "Every clinical trial document is translated in full by a native medical linguist with a clinical background and at least five years' specialist experience, then independently reviewed against the source, in a workflow aligned with ISO 17100. Our strongest teams work into Spanish (European and Latin American) and Portuguese (European and Brazilian), with strong French and Italian teams and coverage across European and Asian languages."),
        ],
        "medical-device-translation/index.html": [
            ("Medical Device Translation: IFUs & Labelling | Latin Link", T("Medical Device Translation: IFU & Labelling")),
            ("<h1 id=\"ph-h\">Medical device translation</h1>",
             "<h1 id=\"ph-h\">Medical device translation: IFUs, labelling and manuals</h1>"),
        ],
        "medical-communications-translation/index.html": [
            ("Medical Publication Translation into English | Latin Link", T("Medical Journal Translation into English")),
            ("<h1 id=\"ph-h\">Publications &amp; medical communications translation</h1>",
             "<h1 id=\"ph-h\">Medical journal and publication translation into English</h1>"),
        ],
        "regulatory-translation-latin-america/index.html": [
            ("Regulatory Translation for Latin America | Latin Link", T("LatAm Regulatory Translation: ANVISA, COFEPRIS")),
        ],
        "languages-regulatory-markets/index.html": [
            ("Medical Translation Languages & Regulatory Markets | Latin Link", T("Spanish, Portuguese & English Languages")),
        ],
        "quality-compliance/index.html": [
            ("Quality & Compliance: ISO 17100 Workflow | Latin Link", T("ISO 17100-Aligned Medical Translation")),
        ],
        "about-governance/index.html": [
            ("About Latin Link & Governance | Language Partners Ltd, London", T("Medical Translation Agency in London")),
        ],
    }
    for rel, pairs in replacements.items():
        p = ROOT / rel
        text = p.read_text()
        for a, b in pairs:
            if a not in text:
                print("miss", rel, a[:60])
            text = text.replace(a, b)
        if rel.startswith("clinical") and "clinical-trial-translation-latin-america" not in text:
            text = text.replace("</article>", "<section class=\"sec prose-page\"><div class=\"wrap prose\">" + clinical_extra() + "</div></section></article>", 1)
        if rel.startswith("medical-device") and "ifu-translation/" not in text:
            text = text.replace("</article>", "<section class=\"sec\"><div class=\"wrap\"><p>For instructions for use as their own job, see <a href=\"../ifu-translation/\">IFU translation services</a>.</p></div></section></article>", 1)
        p.write_text(text)

    # asset version already handled. Ensure new pages use 20261211a (write_page does).


def write_sitemap_and_llms():
    urls = []
    for p in sorted(ROOT.rglob("index.html")):
        rel = p.relative_to(ROOT).as_posix()
        if rel == "index.html":
            loc = ORIGIN + "/"
        else:
            loc = ORIGIN + "/" + rel[: -len("index.html")]
        urls.append(loc)
    body = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc in urls:
        body.append(f"  <url><loc>{loc}</loc><lastmod>2026-12-11</lastmod></url>")
    body.append("</urlset>\n")
    (ROOT / "sitemap.xml").write_text("\n".join(body))
    llms = (ROOT / "llms.txt").read_text()
    extra = "\n## Languages, markets and sectors added December 2026\n"
    for loc in urls:
        if any(k in loc for k in ("spanish", "portuguese", "french", "italian", "english", "european", "brazil", "mexico", "argentina", "colombia", "chile", "peru", "ifu-", "pharmaceutical", "life-sciences", "latin-america/", "abbreviations")):
            extra += f"- {loc}\n"
    if "December 2026" not in llms:
        (ROOT / "llms.txt").write_text(llms.rstrip() + "\n" + extra)
    full = (ROOT / "llms-full.txt").read_text()
    if "December 2026 build" not in full:
        (ROOT / "llms-full.txt").write_text(full.rstrip() + "\n\n## December 2026 build\n" + extra + "\nContact remains projects@latinlink.com. The workflow is aligned with ISO 17100. No rates are published.\n")
    # url history
    hist = ROOT / "urls-ever-published.csv"
    lines = ["url"]
    if hist.exists():
        lines = hist.read_text().splitlines()
    have = set(lines)
    for loc in urls:
        if loc not in have:
            lines.append(loc)
    hist.write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
