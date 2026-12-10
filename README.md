# IT4200 Final

A Flask REST API that provides Pokemon data, regions, towns, battle comparisons and evolution chains in JSON format.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the app

```bash
python app.py
```

The API runs at http://127.0.0.1:8000/

## Run the tests

```bash
pytest
```

## Endpoints

| Method | Path | Description |
| --- | --- | --- |
| GET | `/` | Welcome message and list of endpoints |
| GET | `/status` | Application health status |
| GET | `/pokemon` | All Pokemon, optionally filtered with `?type=` |
| GET | `/pokemon/bug` | All Bug type Pokemon |
| GET | `/pokemon/<id>` | One Pokemon by id |
| GET | `/pokemon/name/<name>` | One Pokemon by name |
| GET | `/pokemon/<id>/evolution` | Evolution chain starting at that Pokemon |
| GET | `/pokemon/<id>/stats` | Base stats and stat total |
| GET | `/types` | Every type in the dataset |
| GET | `/areas` | Every region and its towns |
| GET | `/areas/<region>` | One region and its towns |
| GET | `/random` | A random Pokemon |
| GET | `/battle?first=<id>&second=<id>` | Compare two Pokemon by stat total |
| POST | `/pokemon` | Add a Pokemon |

## Final Exam Improvements

### Task 1 - Merge Conflict

- Created two independent branches: docs/regions and docs/battle.
- Modified the same README description on both branches.
- Merged docs/regions into main successfully.
- Encountered a content conflict when merging docs/battle.
- Resolved the conflict by combining both descriptions.
- Preserved both branches and their changes in the merge history.

### Task 2 - Semantic Versioning

- Established v1.0.0 as the original application baseline using an annotated Git tag.
- Fixed Pokemon filtering to include secondary types.
- Fixed case-sensitive Pokemon name searches.
- Corrected the dictionary key used by the Bug endpoint.
- Verified the existing unit tests after applying the fixes.
- Incremented the patch version to v1.0.1 because these changes correct existing functionality without introducing breaking changes.

### Task 3 - More Semantic Versioning

- Added a GET /status endpoint for application health monitoring.
- Added a unit test to verify the endpoint returns HTTP 200 and an appropriate JSON response.
- Incremented the minor version from v1.0.1 to v1.1.0.
- A minor version increment was selected because the endpoint adds new functionality without breaking the existing API.
- Published annotated Git tags to the remote repository.

### Task 4 - Unit Tests

- Initial testing identified 32 passing tests and 2 failing tests.
- Corrected the application bugs responsible for both failures.
- Added regression coverage for the previously untested Bug endpoint.
- Added tests for consistent Bug filtering and mixed-case type searches.
- Added direct unit tests for find_by_id and total_stats.
- Expanded the original test suite from 34 to 40 tests, including the status endpoint test from Task 3.
- Verified that all tests pass using pytest.

### Task 5 - GitHub Workflow

- Created .github/workflows/python-ci.yml.
- Configured continuous integration for pushes and pull requests targeting main.
- Added support for manually triggering the workflow.
- Configured an Ubuntu runner with Python 3.14.
- Automated dependency installation, Python syntax verification and pytest execution.
- Configured the workflow to fail when syntax errors or unit test failures are detected.

### Task 6 - Update GitHub Workflow

- Improved the existing Python CI workflow.
- Implemented matrix testing for Python 3.13 and 3.14.
- Added pip dependency caching to improve execution efficiency.
- Disabled fail-fast so both Python versions are tested independently.
- Added a 10-minute timeout to prevent indefinitely running jobs.
- Configured pytest to generate JUnit XML test reports.
- Configured GitHub Actions to retain downloadable test reports for seven days.
- Configured report uploading even when tests fail.
- Excluded locally generated test reports from version control.
