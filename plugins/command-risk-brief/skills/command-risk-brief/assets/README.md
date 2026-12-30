# Templates

- `AR25-50-memo-template.dotx`: **Army** AR 25-50 memorandum template (user-supplied, personal metadata removed). Used by `scripts/build_memo.py`, which is not the Navy path — Navy correspondence is built as a standard naval letter with the `docx` skill (see `references/templates.md` section 3). Kept for a user who needs the Army format. A Navy letter template and renderer are not built yet; supplying a command `.dotx` and SECNAV M-5216.5 is what they need.
- `navy-rac-matrix.json`: the DoDI 6055.01 risk assessment code matrix, for `scripts/build_slide.py --matrix`, for a command that rates in RACs rather than on the deliberate risk assessment worksheet. Rating names are mapped to the four the slide colors (RAC 4 and 5 share a color); keep the RAC wording in the text.
- `slide-template.pptx`: plain 16:9 starter (navy theme, Calibri, "Blank" layout). Used by `scripts/build_slide.py` by default.

## Using your organization's templates

1. Written correspondence: the Navy path builds the letter with the `docx` skill, so a template is not required; if your command has a letter `.dotx`, say so and it will be used as the starting point. `scripts/build_memo.py` takes an Army-structured template only (office symbol/date table, MEMORANDUM FOR and SUBJECT lines, "Memo Body Style" numbered paragraphs, signature block, letterhead in the first-page header).
2. Slide: replace `slide-template.pptx` with the unit's `.pptx` or `.potx`, or pass `--template`. Set the theme colors (dk2 = primary, lt2 = tint) in the template, or pass `--palette`. If the master has a banner or logo, keep content clear of it with `--margins L,T,R,B` (inches) and pick a layout with `--layout`. Always open the result in PowerPoint and check it.
