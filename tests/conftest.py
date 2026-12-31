import pytest

failed: set[str] = set()


def pytest_runtest_logreport(report: pytest.TestReport):
    if report.failed:
        failed.add(report.nodeid.rsplit("/", maxsplit=1)[-1])


@pytest.hookimpl()
def pytest_sessionfinish(session: pytest.Session):
    # Only the failure made on purpose is fine. Any other one counts, and so does a
    # test file that cannot be imported.
    if session.testsfailed == 1 and failed == {"test_false.py::test_false"}:
        session.exitstatus = 0
