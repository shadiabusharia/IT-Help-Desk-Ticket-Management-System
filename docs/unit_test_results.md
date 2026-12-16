```
============================= test session starts =============================
platform win32 -- Python 3.12.1, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\Dell\HelpDesk-Unit5\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\Dell\HelpDesk-Unit5
plugins: cov-7.1.0
collecting ... collected 31 items

tests/test_ticket_logic.py::test_valid_ticket PASSED                     [  3%]
tests/test_ticket_logic.py::test_empty_email PASSED                      [  6%]
tests/test_ticket_logic.py::test_empty_subject PASSED                    [  9%]
tests/test_ticket_logic.py::test_empty_description PASSED                [ 12%]
tests/test_ticket_logic.py::test_valid_categories[Hardware] PASSED       [ 16%]
tests/test_ticket_logic.py::test_valid_categories[Software] PASSED       [ 19%]
tests/test_ticket_logic.py::test_valid_categories[Account] PASSED        [ 22%]
tests/test_ticket_logic.py::test_valid_categories[Network] PASSED        [ 25%]
tests/test_ticket_logic.py::test_valid_categories[Printer] PASSED        [ 29%]
tests/test_ticket_logic.py::test_valid_categories[Other] PASSED          [ 32%]
tests/test_ticket_logic.py::test_invalid_category PASSED                 [ 35%]
tests/test_ticket_logic.py::test_unique_ticket_ids PASSED                [ 38%]
tests/test_ticket_logic.py::test_default_priority PASSED                 [ 41%]
tests/test_ticket_logic.py::test_default_status PASSED                   [ 45%]
tests/test_ticket_logic.py::test_creation_timestamp PASSED               [ 48%]
tests/test_ticket_logic.py::test_employee_own_ticket PASSED              [ 51%]
tests/test_ticket_logic.py::test_employee_other_ticket PASSED            [ 54%]
tests/test_ticket_logic.py::test_admin_access PASSED                     [ 58%]
tests/test_ticket_logic.py::test_anonymous_access PASSED                 [ 61%]
tests/test_ticket_logic.py::test_unknown_role PASSED                     [ 64%]
tests/test_ticket_logic.py::test_admin_priority_update PASSED            [ 67%]
tests/test_ticket_logic.py::test_admin_status_update PASSED              [ 70%]
tests/test_ticket_logic.py::test_employee_update_denied PASSED           [ 74%]
tests/test_ticket_logic.py::test_anonymous_update_denied PASSED          [ 77%]
tests/test_ticket_logic.py::test_invalid_status PASSED                   [ 80%]
tests/test_ticket_logic.py::test_invalid_priority PASSED                 [ 83%]
tests/test_ticket_logic.py::test_ownership_preserved PASSED              [ 87%]
tests/test_ticket_logic.py::test_ticket_id_preserved PASSED              [ 90%]
tests/test_ticket_logic.py::test_update_timestamp PASSED                 [ 93%]
tests/test_ticket_logic.py::test_update_actor PASSED                     [ 96%]
tests/test_ticket_logic.py::test_original_ticket_unchanged PASSED        [100%]

=============================== tests coverage ================================
_______________ coverage: platform win32, python 3.12.1-final-0 _______________

Name                  Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------------------
src\__init__.py           0      0      0      0   100%
src\ticket_logic.py      32      0     16      0   100%
-----------------------------------------------------------------
TOTAL                    32      0     16      0   100%
============================= 31 passed in 0.22s ==============================
```

## Verified Local Test Execution

- Execution date: December 15, 2026
- Project version: v0.3.0
- Operating system: Windows
- Python version: 3.12.1
- pytest version: 9.2.0
- pytest-cov version: 7.1.0
- Coverage.py version: 7.18.0

### Final Testing Results

| Metric | Result |
|---|---:|
| Total tests executed | 31 |
| Tests passed | 31 |
| Tests failed | 0 |
| Test pass rate | 100% |
| Executable statements | 32 |
| Missing statements | 0 |
| Statement coverage | 100% |
| Total branches | 16 |
| Partial branches | 0 |
| Branch coverage | 100% |
| Unit test execution time | 0.17 seconds |
| Statement coverage execution time | 0.38 seconds |
| Branch coverage execution time | 0.22 seconds |

### Testing Evidence

- [B01 - Unit Test Execution](../evidence/unit-testing/B01_Unit_Test_Execution.webp)
- [B02 - Code Coverage Results](../evidence/unit-testing/B02_Code_Coverage_Results.webp)
- [B03 - HTML Coverage Report](../evidence/unit-testing/B03_HTML_Coverage_Report.webp)
- [B04 - Branch Coverage Results](../evidence/unit-testing/B04_Branch_Coverage_Results.webp)
- [B05 - HTML Branch Coverage Report](../evidence/unit-testing/B05_HTML_Branch_Coverage_Report.webp)

### Conclusion and Limitations

All 31 automated unit tests passed successfully.
The Python ticket logic module achieved 100% statement
coverage and 100% branch coverage.

These results provide evidence that the tested Python
business logic behaves as expected under the defined
test scenarios.

However, these results do not establish complete
system reliability or security. AppSheet integration,
database persistence, end-to-end authorization,
performance, and usability require separate testing.
