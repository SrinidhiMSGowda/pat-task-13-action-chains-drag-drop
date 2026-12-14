# Task 13: Action Chains drag and drop
Doc: https://docs.google.com/document/d/1PDK3R1GAzLd_nVg6_SnhDdAPO-j6SjcDxnEiI3CouZA/edit

On https://jqueryui.com/droppable/ (the demo is inside an iframe), use Selenium `ActionChains` to drag the white box onto the yellow box.
Include a pytest HTML report with positive and negative test cases.

## Project structure
```
.gitignore
config.py
conftest.py
main.py
pages/base_page.py
pages/droppable_page.py
pytest.ini
requirements.txt
tests/test_task13.py
```

## Setup & run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # if the project uses credentials - fill it in
python main.py
pytest                             # reports/report.html
```

## Notes
- The demo is inside an iframe; the page object switches into it before dragging.
