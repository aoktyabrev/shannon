"""J.0 -- the requirements of Discrete Applied Mathematics, quoted from dumped pages.

As scripts/w_venue.py did for IPL: every rule the merged paper is shaped by is a verbatim
quotation from a page in sources/venue/ (URL, HTTP status and SHA-256 kept beside it), and
this script re-checks each one and writes results/json/j_venue.json.  The live Guide for
Authors answers 403 to this host, as it did for IPL; the newest Internet Archive copy is from
2024-01-08, and everything taken from it is dated evidence, marked so, to be confirmed in a
browser before submission.  What could not be found at all is listed as UNVERIFIED.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from w_venue import sha, text  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VEN = os.path.join(ROOT, "sources", "venue")
G = "dam_guide_for_authors_wayback2024"
LIVE = "dam_guide_for_authors_live_2026-10-16"
QUOTES = [
    # --- the live Guide for Authors, read in a browser by the author on 2026-10-16 and pasted ---
    (LIVE, "article type for a long paper (live)", "Contribution - Full length original research article of more than 10 pages."),
    (LIVE, "Communications go through a board member (live)",
     "Please note that Communications should be sent directly to a member of the Editorial Board chosen by the author."),
    (LIVE, "one appeal, and nothing said about resubmission", "Only one appeal per submission will be considered and the decision will be final."),
    (LIVE, "a preprint is not prior publication (live)",
     "The work described has not been published previously except in the form of a preprint, abstract, published lecture, academic thesis, or registered report."),
    (LIVE, "preprints (live)", "Sharing preprints, such as on a preprint server, will not count as prior publication."),
    (LIVE, "AI support allowed, not as a substitute",
     "Authors preparing a manuscript for this journal may use AI tools to support them. However, these tools must never be used as a substitute for human critical thinking, expertise, and evaluation."),
    (LIVE, "AI declaration: placement (live)", "should be placed in a new section before the reference list"),
    (LIVE, "AI declaration: section title (live)",
     "Title of new section: Declaration of generative AI and AI-assisted technologies in the manuscript preparation process."),
    (LIVE, "AI declaration: the template",
     "Statement: During the preparation of this work the author(s) used [NAME OF TOOL/SERVICE] to [REASON]. After using this tool/service, the author(s) reviewed and edited the content as needed and take(s) full responsibility for the content of the published article."),
    (LIVE, "tool use made clear to readers", "Ensuring the use of any tools or sources, AI based or otherwise, is made clear and transparent to readers."),
    (LIVE, "sources required, PDF not a source", "Submit files with .doc/.docx extensions for Word and .tex for LaTeX files. A PDF is not an acceptable source file."),
    (LIVE, "sources at submission or revision", "You will be asked to provide all relevant editable source files upon submission or revision."),
    (LIVE, "affiliation with postal address", "Ensure that you provide the full name and postal address of each affiliation, including the country name."),
    (LIVE, "abstract length", "abstract that does not exceed 250 words"),
    (LIVE, "keywords", "You are required to provide 1 to 7 keywords for indexing purposes."),
    (LIVE, "highlights", "Highlights should consist of 3 to 5 bullet points, each a maximum of 85 characters, including spaces."),
    (LIVE, "highlights file name", "with the word \"highlights\" included in the file name"),
    (LIVE, "research data, option C", "Cite and link to this dataset in your article."),
    (LIVE, "dataset tag", "Add [dataset] immediately before your reference."),
    (LIVE, "preprint references", "Include the word \"preprint\" or the name of the preprint server as part of your reference, and provide the preprint DOI."),
    (LIVE, "reference list order", "The list of references should be arranged alphabetically and then numbered (numbers in square brackets)."),
    (LIVE, "competing interests via the tool", "Authors with no competing interests to declare should select the option \"I have nothing to declare.\""),
    (LIVE, "the funding sentence", "This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors."),
    (LIVE, "gender-neutral wording", "Wherever possible, avoid using \"he, she,\" or \"he/she.\""),
    (LIVE, "APC only for open access", "For open access articles, all authors understand that they are responsible for payment of the Article Publishing Charge (APC) if the manuscript is accepted."),
    # --- the dated archive copy and the live Elsevier pages, as before ---
    ("dam_journal_page", "what the journal takes",
     "Contributions presented to the journal can be research papers, short notes, surveys, and possibly research problems."),
    (G, "article type for a long paper", "Contribution - Full length original research article of more than 10 pages."),
    (G, "article type for a short paper", "Note - A short self-contained original research article of 10 pages or less"),
    (G, "Communications go through a board member",
     "Please note that Communications should be sent directly to a member of the Editorial Board chosen by the author."),
    (G, "the LaTeX class", "You are recommended to use the Elsevier article class elsarticle.cls to prepare your manuscript and BibTeX to generate your bibliography."),
    (G, "first submission may be a single PDF",
     "You may choose to submit your manuscript as a single Word or PDF file to be used in the refereeing process."),
    (G, "sources are needed for typesetting", "Editable files (e.g., Word, LaTeX) are required to typeset your article for final publication."),
    (G, "a preprint is not prior publication", "Sharing your preprints e.g. on a preprint server will not count as prior publication"),
    (G, "not under consideration elsewhere", "that it is not under consideration for publication elsewhere"),
    (G, "hybrid journal", "Supports open access"),
    (G, "highlights", "include 3 to 5 bullet points (maximum 85 characters, including spaces, per bullet point)"),
    (G, "AI in writing, 2024 wording (stricter than the live policy)",
     "authors should only use these technologies to improve readability and language"),
    (G, "AI declaration: placement", "by adding a statement at the end of their manuscript in the core manuscript file, before the References list"),
    ("elsevier_generative_ai_policy", "the policy's date", "Policy updated June 2026."),
    ("elsevier_generative_ai_policy", "drafting is allowed, substitution is not",
     "AI tools may support drafting or improving clarity, but they must not replace your intellectual contribution."),
    ("elsevier_generative_ai_policy", "AI in the research process goes in Methods",
     "Where AI tools are used as part of the research process rather than manuscript preparation, this use should be described in detail in the Methods section."),
    ("elsevier_generative_ai_policy", "declaration required",
     "Authors should disclose the use of AI tools for manuscript preparation in a separate AI declaration statement included in their manuscript upon submission."),
    ("elsevier_generative_ai_policy", "section title",
     "Declaration of generative AI and AI-assisted technologies in the manuscript preparation process"),
    ("elsevier_generative_ai_policy", "keep records of the use",
     "This may include retaining logs provided by the tool, saving prompts and generated outputs"),
    ("elsevier_pricing_policy", "the subscription route is free in a hybrid journal",
     "Authors publishing in hybrid journals can publish under the subscription model at no cost"),
    ("elsevier_pricing_policy", "the APC range, for reference",
     "fees range between approximately $200 and $11,400 US Dollars, excluding tax"),
]
UNVERIFIED = [
    ("the APC of Discrete Applied Mathematics itself", "shown only on the journal's open access page, not in the guide, and not reachable here; only the Elsevier-wide range is quoted; it applies only if open access is chosen"),
    ("a limit on the number of submissions, or a rule on resubmission after rejection",
     "neither the 2024 copy nor the live guide (2026-10-16) states one; the live guide only allows one appeal per submission"),
]


def main():
    rows, bad = [], 0
    for page, what, q in QUOTES:
        http = open(os.path.join(VEN, page + ".http")).read().strip()
        ok = q in text(page)
        in_sources = ("> " + q) in open(os.path.join(ROOT, "SOURCES.md"), encoding="utf-8").read()
        ok = ok and in_sources
        rows.append({"page": page, "url": open(os.path.join(VEN, page + ".url")).read().strip(), "http": http,
                     "sha256": sha(page)[:16], "what": what, "quote": q, "found": ok,
                     "dated_archive_copy": page == G, "read_in_browser": page == LIVE})
        bad += not ok
    out = {"venue": "Discrete Applied Mathematics (Elsevier)", "quotes": rows, "missing": bad,
           "unverified": [{"item": a, "why": b} for a, b in UNVERIFIED],
           "reading": {
               "article_type": "Contribution (more than 10 pages), confirmed on the live guide; a 13-page paper is a Contribution",
               "format": "LaTeX sources (.tex) are the source files, a PDF is not; sources may be asked for at submission, so they are uploaded at submission",
               "preprints": "the two Zenodo preprints do not count as prior publication",
               "fees": "hybrid journal: the subscription route costs nothing; the journal's own APC is UNVERIFIED",
               "ai": ("the live guide (2026-10-16) allows AI tools in support, never as a substitute, requires a declaration "
                      "section before the reference list with the template wording, and asks that tool use be clear to readers; "
                      "Elsevier's policy (June 2026) puts AI used in the research itself into Methods. The 2024 copy's 'only "
                      "readability and language' is superseded"),
               "resubmission": "no rule stated in the live guide; one appeal per submission",
               "highlights": "encouraged: 3 to 5 bullets of at most 85 characters, separate file with 'highlights' in its name",
               "data": "option C: deposit the data, cite and link the dataset, tag the reference [dataset]",
               "references": "numbered, list alphabetical; preprints marked with the word preprint and their DOI"},
           "all_found": bad == 0}
    json.dump(out, open(os.path.join(ROOT, "results", "json", "j_venue.json"), "w"), indent=2)
    print(f"{len(QUOTES) - bad}/{len(QUOTES)} quotations found; {len(UNVERIFIED)} items UNVERIFIED")
    for r in rows:
        if not r["found"]:
            print("  MISSING", r["page"], ":", r["quote"][:90])
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
