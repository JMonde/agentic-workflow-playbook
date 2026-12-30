"""Build one ATS-tailored CV JSON and regenerate the PDF.

De-identified template: point CVTOOL / CVJS to your own paths.
Never write undocumented skills or certifications into a spec.
"""
import json, os, shutil, subprocess, sys

CVTOOL = os.environ.get("CVTOOL", "<PATH_TO_CV_TOOL>")
CVJS = os.environ.get("CVJS", "<PATH_TO_CV_JSONS>")
CVBASE = os.path.join(CVTOOL, "cv_data.json")
CVOUT = os.path.join(CVTOOL, "Candidate_CV.pdf")
BASE = os.path.join(CVTOOL, "cv_data.base.json")


def build(spec):
    with open(BASE, encoding="utf-8") as f:
        base = json.load(f)
    companies = [e["company"] for e in base["experience"]]
    years = [e["years"] for e in base["experience"]]
    cv = {
        "name": base["name"],
        "title": spec["title"],
        "location": base["location"],
        "summary": spec["summary"],
        "skills": spec["skills"],
        "experience": [
            {"role": spec["roles"][i], "company": companies[i], "years": years[i], "details": spec["details"][i]}
            for i in range(3)
        ],
        "education": base["education"],
        "languages": base["languages"],
        "labels": base["labels"],
        "contact": base["contact"],
    }
    js_path = os.path.join(CVJS, f"cv_{spec['slug']}.json")
    with open(js_path, "w", encoding="utf-8") as f:
        json.dump(cv, f, ensure_ascii=False, indent=2)
    shutil.copyfile(js_path, CVBASE)
    res = subprocess.run(
        [sys.executable, os.path.join(CVTOOL, "generate_docs.py"), "--cv", "--cv_json", CVBASE, "--cv_output", CVOUT],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    ok = "[OK]" in res.stdout and os.path.exists(CVOUT) and os.path.getsize(CVOUT) > 0
    return {"slug": spec["slug"], "ok": ok, "bytes": os.path.getsize(CVOUT) if os.path.exists(CVOUT) else 0, "stdout": res.stdout[-300:]}


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        specs = json.load(f)
    for spec in specs:
        print(json.dumps(build(spec), ensure_ascii=False))
