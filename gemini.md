# Project Constitution (gemini.md)

**Project:** Selenium Java to Playwright JS/TS Migration
**Status:** Initialization

## 1. Data Schemas
### Input (Java Selenium Source)
```json
{
  "source_code": "String (Raw Java code using Selenium/TestNG)",
  "source_filename": "String (Optional, e.g., 'LoginTest.java')"
}
```

### Output (Playwright TypeScript Payload)
```json
{
  "files": [
    {
      "path": "String (Relative path, e.g., 'tests/login.spec.ts')",
      "content": "String (Transpiled Playwright Code)",
      "language": "typescript"
    }
  ],
  "logs": [
    "String (Conversion notes, warnings, or manual intervention needed)"
  ]
}
```

## 2. Behavioral Rules
- **Prioritize Readability**: Do not aim for a strict 1:1 line mapping if a more idiomatic Playwright pattern exists.
- **Language**: Output in **TypeScript** (preferred) or JavaScript.
- **Framework**: Use **Playwright Test** runner features (e.g., `test`, `expect`).
- **Structure**: Convert Page Object Models if detected, otherwise keep as single script.


## 3. Architectural Invariants
*To be defined during Discovery and Architecture phases.*

## Maintenance Log
- Initialized metadata files.
- Built full Flask backend with CodeLLAMA integration.
- Designed premium UI with Transformation Overlay and PrismJS highlighting.
- Verified local deployment via `run.sh` on port 5001.
