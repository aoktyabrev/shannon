"""J -- the upload set for Discrete Applied Mathematics, built from paper/ and checked by
compiling it in an empty directory (the journal treats .tex as the source, not the PDF)."""
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "paper")
OUT = os.path.join(P, "package")
FILES = ["dam.tex", "dam-abstract.tex", "dam-content.tex", "tab-codes.tex", "tab-shapes.tex",
         "refs.bib", "dam.bbl", "dam.pdf", "highlights.txt"]


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT)
    for f in FILES:
        shutil.copy(os.path.join(P, f), OUT)
    with tempfile.TemporaryDirectory() as t:
        for f in FILES:
            if f != "dam.pdf":
                shutil.copy(os.path.join(OUT, f), t)
        for _ in range(2):
            r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "dam.tex"], cwd=t, capture_output=True, text=True)
        log = open(os.path.join(t, "dam.log"), errors="replace").read()
        ok = os.path.exists(os.path.join(t, "dam.pdf")) and "Overfull" not in log and "undefined" not in log
        pages = subprocess.run(["gs", "-q", "-dNODISPLAY", "-dNOSAFER", "-c",
                                f"({os.path.join(t, 'dam.pdf')}) (r) file runpdfbegin pdfpagecount = quit"],
                               capture_output=True, text=True).stdout.strip()
    z = os.path.join(P, "dam-submission.zip")
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in FILES:
            zf.write(os.path.join(OUT, f), f)
    md5 = hashlib.md5(open(z, "rb").read()).hexdigest()
    with open(os.path.join(OUT, "MANIFEST.txt"), "w") as m:
        m.write("Upload set for Discrete Applied Mathematics (Contribution), built by scripts/j_package.py\n\n")
        m.write("dam.tex + dam-abstract.tex + dam-content.tex + tab-*.tex + refs.bib + dam.bbl  LaTeX sources (elsarticle)\n")
        m.write("dam.pdf          the compiled manuscript, for reference\nhighlights.txt   3-5 highlights, each <= 85 characters\n\n")
        m.write("Not in this set, produced in Editorial Manager at submission: the competing-interests declaration\n"
                "(the declarations tool; choose \"I have nothing to declare\"), and the data link\n"
                "(doi:10.5281/zenodo.23234251).\n")
        m.write(f"\nclean compile in an empty directory: {'yes' if ok else 'NO'}; pages: {pages}; zip md5 {md5}\n")
    print(open(os.path.join(OUT, "MANIFEST.txt")).read())
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
