# Model Integration and Compatibility Validation Log

> **Localization Note:** English translation of [`docs/model-validation.md`](../../../docs/model-validation.md) for human readers.

> Corresponds to Chapter 6 of the project plan. Run the same codebase version and test suite across all providers without provider-specific code forks; count only providers that pass real-world testing (each provider counted once); record failing providers honestly in [limitations.md](limitations.md) without fabrication or exaggeration.

## 1. Integration Plan

| Provider | Model | Access Method | Role | Status |
|---|---|---|---|---|
| DeepSeek | As observed in actual test | Cloud API | Baseline validation | Pending integration |
| MiniMax | As observed in actual test | Cloud API | Baseline validation | Pending integration |
| Anthropic (Claude) | As observed in actual test | Cloud API / Agent host | Extended validation | Budget permitting |

## 2. Validation Record Table

| Provider | Model Name & Version | Access Method | Test Cases | Command Run | Expected Result | Actual Result | Passed |
|---|---|---|---|---|---|---|---|
| DeepSeek |  |  | Cases 1/2/3 |  | DRC = 0, rule violations ≤5 |  |  |
| MiniMax |  |  | Cases 1/2/3 |  | DRC = 0, rule violations ≤5 |  |  |
| Claude |  |  | Cases 1/2/3 |  | DRC = 0, rule violations ≤5 |  |  |

## 3. Recording Requirements

1. **Model Name & Version**: Record the exact model identifier returned by the API (e.g., `deepseek-chat` and invocation date), not vague labels like "latest";
2. **Command Run**: Complete copy-pasteable command including working directory and flags;
3. **Expected Result**: Pass criteria consistent with `cases/caseX/expected.md` (translated in `locales/en/cases/caseX/expected.md`);
4. **Actual Result**: DRC error count, number of rule violations, and list of failing items;
5. **Passed**: Pass / Fail (if Fail, record the exact failing step and error message);
6. Save a matching `run-log.md` alongside each test row to guarantee traceability.

## 4. Testing Discipline

- All providers use the same codebase, same knowledge base, and same prompts;
- Temperature, max tokens, and other sampling parameters are fixed and logged during testing;
- Run each case/group 3 times and take the median result, noting variance in the report;
- API keys are injected via environment variables only—never committed to the repo, logs, or screenshots.
