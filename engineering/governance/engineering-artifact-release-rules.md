# GAP-NLP Engineering Artifact rc.1 Release Rules｜工程產物 RC 發版規則

## C-03 release-candidate publication contract｜候選版發布契約

# 1\. Release identity｜發版識別

The published April 2026 paper is the sole V1 normative baseline and already establishes the protocol identity and compliance claim as GAP-NLP-1.0. This document versions post-publication engineering artifacts only. The first engineering artifact bundle is labeled rc.1; every package, validator, test vector, implementation guide, or release note that claims this bundle MUST identify that engineering artifact version. The rc suffix MUST NOT be used to imply that the published GAP-NLP-1.0 protocol identity is provisional.

2026 年 4 月已發表論文是 V1 唯一 normative baseline，且已建立 GAP-NLP-1.0 的 protocol identity 與 compliance claim。本文件只管理發表後的工程產物版本。首個 engineering artifact bundle 標記為 rc.1；套件、validator、test vectors、Implementation Guide 與 release notes 若引用該 bundle，必須標示工程版本。rc 後綴不得被解讀為已發表 GAP-NLP-1.0 本身仍是候選版。

# 2\. RC status｜RC 狀態

* Engineering RC｜工程候選版是可實作、可測試、可引用的發表後工程產物套件。  
* RC 期間允許依語料壓測、一致性測試及外部可實作性結果變更。  
* Engineering RC 不等於 Specification Artifact Freeze，也不改變已發表 GAP-NLP-1.0 的 V1 identity。  
* Baseline Freeze 只凍結基準測試，不凍結規格。  
* Engineering RC 不建立額外法律效果、責任盾或 adoption 身分，也不得改寫論文既有 liability posture。

# 3\. Required rc.1 artifacts｜rc.1 必要產物

* 完整且版本固定的工程產物套件。  
* Published GAP 1.0 paper｜已發表 GAP 1.0 論文是 V1 唯一規範邊界；Framework Axioms 與 Protocol Eligibility Test 僅為發表後工程分類，不得增加或改寫 V1。  
* Governance & Versioning v0.1 與 Adoption Registry Rules。  
* rc.1 changelog，清楚列出新增、變更、未定與相容性影響。  
* 已知問題與尚未完成的 Freeze Criteria。  
* Architecture Diagram 與 Runtime Flow Diagram，分開發布。  
* 對應的測試向量／驗證器版本；尚未完成時須明示 unavailable，而非暗示已通過。

# 4\. Changelog classes｜變更紀錄分類

* Added｜新增：新規範、欄位、測試或文件。  
* Changed｜變更：既有語義或介面改動。  
* Clarified｜澄清：不改變規範結果的說明。  
* Deprecated｜棄用：仍有效但預告未來移除。  
* Removed｜移除：已不再有效。  
* Fixed｜修正：錯字、範例或驗證器錯誤。  
* Open｜未定：RC 期間仍需壓測或治理決定。

# 5\. RC change rule｜RC 變更規則

Any engineering-artifact change after rc.1 MUST be recorded publicly. A change that would alter the published V1 meaning is not an RC-level normative change; it MUST be classified as a V2 candidate clarification/extension or as a conflict to be corrected downstream. Editorial corrections that do not change V1 meaning may remain within the same engineering artifact version when the correction history is visible.

rc.1 之後的所有工程產物變更都必須公開記錄。任何會改變已發表 V1 意義的內容，不得以 RC 規範變更處理；必須分類為 V2 candidate clarification／extension，或視為 downstream conflict 修正。不改變 V1 意義的編輯修正，可在修正歷史可見時留於同一工程產物版本。

# 6\. Compatibility declaration｜相容性聲明

* 每次 RC 必須列出上一 RC 的 compatible／breaking 差異。  
* 測試向量與 validator 必須綁定規格版本。  
* 不得用新版 validator 回溯宣稱舊實作當時不符合。  
* 實作者聲明必須寫出支援的完整 RC 版本。

# 7\. Public claims｜公開聲明

* 允許：implements GAP-NLP-1.0；engineering artifacts: rc.1；tested against engineering artifact rc.1。  
* 不得：以 engineering RC／Freeze 宣稱此時才建立 GAP-NLP-1.0；亦不得宣稱 certified safe、endorsed 或額外 liability shield。  
* 第一方實作可標示 first-party implementation，但不因此成為獨立 adopter。  
* Early Implementer／test participant 是後續 governance 身分，不是 published V1 identity 或 compliance 的前置條件。

# 8\. Exit criteria for RC｜RC 退出條件

The engineering artifact bundle remains in RC until its published engineering Freeze Criteria are satisfied. These criteria govern artifact maturity only. They do not determine whether the April 2026 GAP-NLP-1.0 protocol exists or whether the paper made its stated compliance claim. Independent implementability, reproducible validators, and complete guidance are retained as post-publication engineering/V2 evidence.

只有在 engineering artifact bundle 的 Freeze Criteria 完成後，該工程 bundle 才可退出 RC。此退出條件只表示工程產物成熟度，不決定 2026 年 4 月已發表 GAP-NLP-1.0 是否存在。可重複 validator、完整 Guide 與 independent implementability 保留為 post-publication engineering／V2 evidence。

# 9\. Release checklist｜發版檢查

* 版本名稱完整且所有產物一致。  
* Changelog 與 known issues 公開。  
* 規格、圖、測試與驗證器的版本關係可追溯。  
* 所有 breaking change 已說明遷移。  
* Engineering freeze 未被誤寫成 GAP-NLP-1.0 protocol identity 的成立條件；endorsement 或額外法律效果未被宣稱。  
* 公開 issue tracker 可用，未依賴私下作者解釋。

