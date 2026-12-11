# Task 13: Action Chains drag and drop
Doc: https://docs.google.com/document/d/1PDK3R1GAzLd_nVg6_SnhDdAPO-j6SjcDxnEiI3CouZA/edit

On https://jqueryui.com/droppable/ (the demo is inside an iframe), use Selenium `ActionChains` to drag the white box onto the yellow box.
Include a pytest HTML report with positive and negative test cases.

## Setup & run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest            # writes reports/report.html
```

## Rules (from the task doc)
- [ ] `.py` files with proper function names and comments
- [ ] pytest HTML report generated (`reports/report.html`)
- [ ] No real credentials committed (use `.env`)
- [ ] Pushed to GitHub, repo URL pasted in the Zen portal
