# Pipeline diagram

\`\`\`mermaid
flowchart TD
    A[CLI arguments] --> B[Load optional inputs]
    B --> C[Discover workflow YAML]
    C --> D[Parse with duplicate-key checks]
    D --> E[Resolve local reusable workflows]
    E --> F[Evaluate WS rules]
    F --> G[Apply suppression policy]
    G --> H[Write baseline snapshot]
    H --> I[Filter known findings]
    I --> J[Apply config overrides]
    J --> K[Text / JSON / SARIF]
    K --> L[Fail-on exit threshold]
\`\`\`

The diagram describes the current CLI ordering. In particular, baseline writing happens before baseline filtering and configuration overrides.
