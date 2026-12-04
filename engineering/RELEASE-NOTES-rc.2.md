# GAP-NLP Engineering Artifact rc.2 — Paper-alignment Release｜論文對齊發布

Release date｜發布日期：2026-12-04
Tag｜標籤：`engineering-artifacts-rc.2`
Predecessor｜前一版：Engineering Artifact rc.1 (never published as a public tag｜未曾以公開標籤發布)

## 1. Normative authority boundary｜規範權威邊界

The published April 2026 paper, "THE GAP: A Neutral Layer Standard for Irreversible Digital Decisions", DOI [10.2139/ssrn.6689078](https://doi.org/10.2139/ssrn.6689078), is the sole normative baseline for GAP-NLP-1.0 V1.｜2026 年 4 月已發表論文是 GAP-NLP-1.0 V1 的唯一規範基準。

Engineering Artifact rc.2 versions post-publication engineering materials only. It does not create, replace, supersede, or retroactively redefine GAP-NLP-1.0 V1.｜rc.2 只為發表後工程產物編版；不建立、不取代、不凌駕，也不回溯改寫 GAP-NLP-1.0 V1。

The machine-readable specification files at the repository root (`udia-v1.json`, `udia-v1.zh-Hant.json`, `wsca-v1.json`, `wsca-v1.zh-Hant.json`) are unchanged by this release.｜本次發布不變更根目錄的機讀規格檔。

GAP standard documents are maintained in Traditional Chinese and English. Eighteen-language localization applies to Akira-controlled first-party GAP Apps; independent third parties have no language-count requirement.｜GAP 標準文件只維護繁體中文與英文；18 語在地化只適用於第一方 App，第三方沒有語言數量要求。

## 2. Purpose｜目的

Align downstream engineering materials with the paper's two parallel trigger families — UDIA critical-point (Notsure) and WSCA spiral-float (THEGREY) — while preserving the published V1 identity.｜讓下游工程產物對齊論文的兩個平行觸發族群，並維持已發表 V1 身分不變。

## 3. Artifact binding register｜產物綁定清冊

All paths are relative to this tag. Every file is bound by the tag commit; SHA-256 values are listed in `MANIFEST-rc.2.md`.｜所有路徑以本標籤為準；各檔 SHA-256 見 `MANIFEST-rc.2.md`。

| Task | Artifact｜產物 | Path | Authority class｜權威層級 |
|---|---|---|---|
| — | Published paper｜已發表論文 | DOI 10.2139/ssrn.6689078 | NORMATIVE (sole V1 authority) |
| — | Machine-readable specification｜機讀規格 | `/udia-v1.json`, `/wsca-v1.json` (+ zh-Hant) | Published V1 specification data |
| C-01 | Framework Axioms v0.2｜框架公理 | `governance/framework-axioms-v0.2.md` | Post-publication engineering interpretation |
| C-06/C-07 | Governance & Versioning v0.2｜治理與版本政策 | `governance/governance-and-versioning-v0.2.md` | Post-publication governance |
| C-03 | Engineering Artifact Release Rules｜工程產物發版規則 | `governance/engineering-artifact-release-rules.md` | Post-publication engineering |
| C-04/C-05 | Privacy Boundary & Event Schema v0.2｜隱私邊界與事件結構 | `schema/privacy-boundary-and-event-schema-v0.2.md` | V1 operationalization + V2 extended profile (labelled inline) |
| C-16 | Implementation Guide v0.2｜實作指南 | `guide/implementation-guide-v0.2.md` | V1 operationalization + V2 (labelled inline) |
| C-29 | Architecture / Runtime Flow Diagrams｜架構圖與執行流程圖 | `diagrams/` | Engineering; kept separate |
| C-12 | Test vectors (48, synthetic)｜測試向量 | `vectors/c12-test-vectors.csv` | V1 claim-alignment vector evidence |
| C-14 | Protocol validation results｜協定驗證結果 | `validation/c14-protocol-validation.csv` | 47 V1 claim-alignment PASS; 1 V2 NOT_RUN (P12-BND-01) |
| C-15 | Implementation validation results｜實作驗證結果 | `validation/c15-implementation-validation.csv` | 32/32 expected = validator result; 32/32 self-test PASS |
| C-17 | Reference implementation｜參考實作 | `reference/` | Engineering evidence; no normative authority; 16/16 unit tests PASS |
| — | Public issue tracker｜公開問題追蹤器 | https://github.com/thegap-framework/thegap-framework/issues | Governance channel (Governance §11) |

## 4. Changelog from rc.1｜rc.1 至 rc.2 變更紀錄

### Added｜新增
- Explicit authority-scope labels separating published V1 claims, V1 operationalization, V2 extensions, engineering evidence and publication status.｜明確權威範圍標示。
- This binding register, a manifest with per-file SHA-256, and a known-issues ledger.｜綁定清冊、逐檔雜湊清單與已知問題帳本。
- Reference implementation exposes `engineering_artifact_version` in its output.｜參考實作輸出加上工程產物版本欄位。

### Changed｜變更
- Trigger handling preserves UDIA critical-point and WSCA spiral-float as parallel architectures; WSCA is not treated as a UDIA subtype.｜兩個觸發族群維持平行。
- Validator evidence is classified as claim-alignment evidence. Exact string matching may be an engineering test but is not the paper's universal or sole V1 criterion.｜驗證器證據改列為主張對齊證據；精確字串比對不升格為唯一 V1 判準。
- Release, freeze, registry, independent implementation and independent adoption are post-publication engineering or V2 evidence, not retroactive prerequisites for V1 identity.｜發布、凍結、登錄、獨立實作與採用不是 V1 的回溯前置條件。
- Language policy split: bilingual standard documents, eighteen-language first-party Apps, no language-count rule for third parties.｜語言政策拆分。
- Reference implementation: `PROTOCOL_VERSION` rebound from `GAP-NLP-1.0-next-rc-draft` to `GAP-NLP-1.0`, plus `ENGINEERING_ARTIFACT_VERSION = "rc.2"`, as its own README required at release.｜參考實作依其 README 要求於發布時重新綁定版本標示。
- C-12 test vectors: licence status changed from "internal evaluation only; public reuse TBD" to CC BY 4.0 (repository licence) by the rights holder at publication. The column in the CSV keeps its recorded historical value.｜測試向量於公開時由權利人改採 CC BY 4.0；CSV 欄位保留原紀錄值。

### Fixed｜修正
- Removed engineering wording that could imply an RC or freeze event created GAP-NLP-1.0, or that a later validator could retroactively invalidate an earlier implementation.
- Removed single-trigger drift, registry-gate drift, universal eighteen-language drift, and promotion of implementation details into V1 authority.
- `reference/test_reference.py` imported a non-existent module name (`gap_reference_v2`); now imports `gap_reference`. Test logic unchanged.｜測試檔匯入名稱錯誤已修正，測試邏輯不變。

## 5. Compatibility declaration｜相容性聲明

- V1 compatibility: rc.2 is paper-aligned and subordinate to the published V1 paper.｜rc.2 與論文對齊並從屬於論文。
- rc.1 materials remain usable when their authority scope is explicit and their outputs do not contradict the two-trigger architecture or paper boundaries.｜rc.1 材料在權威範圍明確且不違反雙觸發架構時仍可用。
- Engineering-breaking conditions (migration required): treating UDIA as the only trigger family; treating exact matching as the sole V1 rule; making registry/freeze/adoption a V1 prerequisite; imposing eighteen languages on third parties.｜需遷移的工程不相容條件。
- No retroactive invalidation: rc.2 results cannot be used to claim an implementation failed a version or profile it was not tested against at the time.｜不得回溯否定。

## 6. Migration notes for rc.1 consumers｜rc.1 使用者遷移說明

1. Declare the exact engineering artifact version used (`rc.2`).
2. Map trigger handling to both UDIA critical-point and WSCA spiral-float.
3. Add authority scope to every test result; keep V2 results out of V1 PASS counts.
4. Remove language-count conformance checks for third parties.
5. Do not use release, freeze, registry or adoption status as a retroactive V1 gate.

## 7. Known issues｜已知問題

- KI-01 RESOLVED｜已解決：public tag, archive and release URL are bound by this release.
- KI-02 RESOLVED｜已解決：public issue tracker bound (GitHub Issues of this repository).
- KI-03 RESOLVED｜已解決：reference code bound at `reference/` in this tag.
- KI-04 RESOLVED｜已解決：udia-v1.json source-verified (commit fcb2df6, SHA-256 664394e7…); UDIA 82 and WSCA 90 spec-ID anchors are published on the standard site https://thegap-framework.github.io/thegap-framework/.
- KI-06 OPEN (V2/GEO evidence only)｜未結（僅 V2／GEO 證據）：82-context external corpus evidence is 80/82 complete, 2 partial (A1-6, F2-1). This evidence does not amend or reinterpret GAP-NLP-1.0 and is not part of this release.
- KI-07 OPEN｜未結：independent adoption remains externally dependent; it is not a V1 or rc.2 prerequisite. First-party Notsure and THEGREY do not count as independent adoption.
- KI-08 SUPERSEDED｜已取代：the 12 internal pilot pages (C-09/C-10) are superseded by the public spec-ID anchors (UDIA 82, WSCA 90) on the standard site.
- KI-09 OPEN｜未結：`governance/governance-and-versioning-v0.2.md` §20 contains a sentence truncated in the source document ("This v0.2-draft po"). It is published verbatim; a correction will follow the Governance change process (§6).｜治理文件第 20 節原稿有一句不完整，照原文發布，修正依治理文件第 6 節流程處理。
- KI-10 OPEN｜未結：bound documents retain their internal "v0.2-draft" labels verbatim. Within this release they are the published rc.2 versions; any relabelling will be a recorded change.｜所綁文件保留原「v0.2-draft」標示；於本版即為公開的 rc.2 版本。
- KI-11 OPEN｜未結：C-14 observed outputs were recorded from a single model label (GPT-5.6 Sol, 2026-09-16/17). They are claim-alignment evidence, not a multi-model benchmark.｜C-14 觀察輸出只來自單一模型標示。

## 8. Public claim rules｜公開聲明規則

- Allowed｜可用："implements GAP-NLP-1.0"; "engineering artifacts: rc.2"; "tested against Engineering Artifact rc.2" — only when the named tests were actually run.
- Required qualifier｜必要限定：the April 2026 published paper remains the sole V1 normative baseline.
- Prohibited｜禁止：rc.2 created or finalized GAP-NLP-1.0; certified safe; endorsed; legally compliant by virtue of GAP; independently adopted when only first-party evidence exists.

## 9. Licence｜授權

CC BY 4.0, as stated in the repository `LICENSE`.
