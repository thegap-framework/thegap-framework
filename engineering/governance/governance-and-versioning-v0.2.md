# GAP Governance & Versioning v0.2-draft｜治理、版本與採用登錄規則修訂草案

## C-06 / C-07 public governance baseline｜公開治理基準

# 1\. Purpose and authority｜目的與效力

This document defines how GAP specifications change, how releases are identified, and how implementations enter or leave public registries. It exists so that implementers can rely on public rules rather than private, case-by-case explanations.

本文件定義 GAP 規格如何變更、版本如何識別，以及實作如何進入或退出公開登錄。目的在於讓外部實作者依賴公開規則，而不是作者逐案、私下補充。

# 2\. Governing principles｜治理原則

* Public record first｜公開紀錄優先：所有規範性變更、理由與決定必須留下可公開追溯的 issue、變更紀錄或版本發布紀錄。  
* No silent rewrites｜不得靜默改寫：已發布版本不得在不更換版本號與變更紀錄的情況下改變規範意義。  
* Specification over private guidance｜規格優先於私下說明：公開規格與公開 issue 的決議構成可依賴的解釋來源；私訊不創造規範。  
* Compatibility is explicit｜相容性必須明示：每次發布都要說明是否相容、影響哪些實作者及遷移方式。  
* Conformance is objective｜一致性判定客觀化：登錄以公開規格、測試向量與驗證結果為基礎。  
* Conformance ≠ Endorsement｜符合規格不等於官方背書：技術通過與官方認可永久分層。

# 3\. Normative sources｜規範來源

For GAP-NLP-1.0 V1, the published April 2026 paper is the sole normative baseline. Post-publication specifications, release notes, public decisions, validators, registries, and engineering artifacts may operationalize or extend that baseline only when their authority class is explicit. They cannot retroactively redefine or invalidate published V1. Drafts, conversations, product copy, private messages, model outputs, and unpublished diagrams remain non-normative.

對 GAP-NLP-1.0 V1 而言，2026 年 4 月已發表論文是唯一 normative baseline。發表後的規格文件、release notes、公開決議、validator、registry 與工程產物，只有在 authority class 明確時才能 operationalize 或延伸該 baseline，不得回頭重定義或否定已發表 V1。草稿、對話、產品文案、私訊、模型回答與未發布圖表仍不具規範效力。

# 4\. Version model｜版本模型

## 4.1 Pre-release and RC｜預發布與候選版

Versions below 1.0 remain changeable. Release candidates use the form 1.0-rc.N. An RC is a reviewable engineering target, not a frozen Final specification. Baseline Freeze and Specification Freeze are separate events.

1.0 以前的版本仍可變更；候選版使用 1.0-rc.N。RC 是可審查的工程目標，不是已凍結的 Final。Baseline Freeze 與 Specification Freeze 是兩件不同的事。

## 4.2 Final releases｜正式版

* MAJOR：不相容的規範或介面變更。  
* MINOR：向下相容的新能力、欄位或澄清。  
* PATCH：不改變既有規範意義的錯字、範例、勘誤或安全修補。

Post-publication engineering release labels MUST NOT be used until the corresponding artifacts and change record are public. Engineering Freeze Criteria determine only the maturity of that engineering bundle. They do not determine whether GAP-NLP-1.0 V1 exists or is Final: the published April 2026 paper already establishes the V1 protocol identity and compliance claim.

# 5\. Required release artifacts｜每次發布的必要產物

* 唯一版本識別與不可混淆的 release 名稱。  
* 該版本的完整規格內容或固定可解析的版本頁。  
* Changelog：新增、變更、棄用、移除、修正與相容性影響。  
* Migration notes：若實作者需採取行動，須提供具體遷移方式。  
* Known issues：尚未解決但不阻擋發布的已知問題。  
* 對應的測試向量／驗證器版本，或清楚標示尚未提供。  
* 公開決議與 issue 的可追溯連結。

# 6\. Change process｜規格變更流程

* 1｜Issue：在公開 issue tracker 提出問題、缺口或變更需求。  
* 2｜Classify：標記為 editorial、clarification、compatible、breaking、privacy/security 或 governance。  
* 3｜Proposal：說明問題、規範文字、相容性、遷移、測試與被拒方案。  
* 4｜Public review：保留公開評論與反例；需要時加入測試向量。  
* 5｜Decision：接受、修改、延後或拒絕；決定與理由均公開。  
* 6｜Implementation：同步修改規格、測試、驗證器與指南。  
* 7｜Release：只有在版本號、changelog 與相容性聲明完成後才生效。

Private discussions MAY inform a proposal but MUST be restated publicly before they can affect the specification. No implementer may be required to rely on private author guidance.

# 7\. Decision authority｜決策權與限制

Until a broader governance body is established, the maintainer may accept or reject specification changes, but every normative decision MUST cite public evidence and record its rationale. Maintainer discretion cannot waive conformance requirements for a favored implementation or create an unpublished exception. For implementation-specific conformance, recognition, suspension, removal, or appeal decisions, the conflict-of-interest and second-review rules in §20 apply and override single-maintainer convenience.

在更廣泛的治理機構成立前，維護者可接受或拒絕變更；但每一項規範性決定都必須引用公開依據並記錄理由。維護者不得為特定實作豁免一致性要求，也不得創造未公開例外。

# 8\. Compatibility policy｜相容政策

* 新增 optional 能力不得改變既有必要行為。  
* 新增 mandatory 行為、移除既有行為或改變既有語義，原則上屬 breaking change。  
* 實作者不得被未聲明的行為差異判定為不符合。  
* 驗證器與規格衝突時，以已發布規格為準，並公開修正驗證器或發布規格勘誤。  
* 任何 compatibility claim 必須指明規格版本，不得只寫「支援 GAP」。

# 9\. Deprecation policy｜棄用政策

Deprecation is a staged process, not silent removal. A deprecated element remains valid until a release explicitly removes it.

* 在規格與 changelog 明確標示 deprecated。  
* 說明原因、替代方式、影響範圍與預計移除的最早版本。  
* Final 1.x 中，原則上至少保留一個 MINOR release 的遷移窗口。  
* 移除須進入 MAJOR release；隱私或安全緊急風險可例外，但必須公開理由、影響與替代方案。  
* 棄用期間，驗證器不得把仍有效的舊用法直接判為不符合。

# 10\. Corrections and emergency changes｜勘誤與緊急變更

Editorial corrections may use PATCH releases only when normative meaning is unchanged. A privacy or security emergency may use an accelerated review, but MUST still publish the issue, decision, affected versions, mitigation, migration path, and follow-up review. Emergency authority cannot be used for convenience or product deadlines.

# 11\. Public issue tracker rules｜公開 issue tracker 規則

* 所有規格問題、澄清、爭議與登錄申訴均使用公開 tracker。  
* 每個 issue 必須有類型、受影響版本、預期結果與可驗證案例。  
* 含敏感資訊時先移除決策內容與個資；必要時只公開足以驗證結構的最小證據。  
* 公開提問是允許的；依賴作者私下指導完成實作則不符合 Independent Implementability Test。  
* 未被正式接受並納入版本的 issue 回覆，不得被當作新的規範。

# 12\. Registry architecture｜採用登錄架構

The registry has two independent layers. Passing one does not imply the other.

登錄分成兩個獨立層級，通過其中一層不推定另一層。

## 12.1 Conformant Implementations Registry｜符合規格實作登錄

Objective layer. An implementation is listed when it passes the published conformance requirements for a named Final protocol version and supplies reproducible evidence. This listing means technical conformance only.

## 12.2 Recognized / Reference Implementations｜認可／參考實作

Governance layer. Recognition may consider documentation quality, maintenance, transparency, interoperability, security handling, and ecosystem usefulness. Recognition is discretionary, separately reasoned, and revocable. It MUST NOT change the objective conformance result.

# 13\. Pre-Final status｜Final 前的狀態

For post-publication governance evidence, an external party may be identified as an Early Implementer or test participant until the relevant registry/governance process is operational. First-party implementations and author-controlled open-source implementations do not count as independent adoption evidence. This classification is V2 governance infrastructure and does not alter the already-published GAP-NLP-1.0 V1 identity or compliance claim.

在發表後的治理證據層，相關 registry／governance 流程尚未可運作前，外部參與者可標為 Early Implementer 或測試參與者；第一方實作及作者控制的開源實作不計為 independent adoption evidence。這是 V2 governance infrastructure，不改變已發表 GAP-NLP-1.0 V1 的 identity 或 compliance claim。

# 14\. Conformant registration requirements｜符合規格登錄條件

* 實作名稱、維護主體與可聯絡的公開窗口。  
* 明確聲稱所符合的 protocol 與版本。  
* 可重複的 validator（驗證器）結果及必要測試證據。若實作呈現中性位置，還必須提交 presentation de-bias test（呈現去偏測試）證據：順序策略、至少三種順序變體、位置效應結果、篇幅／視覺強度／互動成本／語音先後檢查，以及公開測試連結；缺任一項不得登錄為 Conformant（符合規格）。  
* 實作版本或可識別 build。  
* 已知例外、選配能力與未涵蓋範圍。  
* 不得把登錄描述為認可、法律效果、責任盾或注意義務完成。

# 15\. Registry states｜登錄狀態

* Submitted｜已提交：資料已收到，尚未判定。  
* Under Review｜審查中：證據正在驗證。  
* Conformant｜符合規格：指定版本的客觀要求已通過。  
* Suspended｜暫停：有具體疑義，等待補證或修正。  
* Removed｜除名：已不符合或持續錯誤陳述。  
* Archived｜封存：實作停止維護或只支援已淘汰版本；保留歷史紀錄。

# 16\. Registration decision process｜登錄決策

* 申請與證據公開提交。  
* 以申請所指版本的公開規格與驗證器審查。  
* 公布 pass／fail、失敗項目與可重現資訊。  
* 通過者列入 Conformant Registry；是否進入 Recognized／Reference Registry 另案決定。  
* 所有狀態變更保留歷史，不以覆寫方式抹除過去結果。

# 17\. Suspension and removal｜暫停與除名

Suspension or removal requires an evidence-based reason and notice. Valid grounds include failed conformance for the claimed version, unverifiable or falsified evidence, persistent materially false claims, or refusal to correct a misleading endorsement claim.

* 先公開具體問題與受影響的 claim。  
* 提供合理的補證或修正窗口；緊急安全／隱私風險可先暫停。  
* 決定須指出依據、證據、狀態與恢復條件。  
* 修正後可重新申請；歷史狀態不刪除。  
* 不得因批評、競爭關係或不受維護者喜愛而除名。

# 18\. Disputes and appeals｜爭議與申訴

* 申訴必須指出被爭議的規格條文、測試或證據。  
* 由未主導原判定且不存在相關利益衝突的人複核。若原判定者同時控制、顧問、資助或實質受益於相關實作，必須迴避，且不得成為唯一複核者。若目前找不到符合條件的第二審查者，申訴或登錄判定保持 pending，並公開說明限制；不得以單一維護者身分自行完成第二審。  
* 有歧義時先修正規格或測試，不得以私下解釋要求實作者服從。  
* 最終決定、理由與後續規格變更均保留在公開紀錄。

# 19\. Claims policy｜對外聲明規則

* 允許：『Implementation X conforms to GAP-NLP version Y』，前提是登錄狀態與版本一致。  
* 不得：把 Conformant 稱為 approved、endorsed、certified safe、liability shield 或具法律保證。  
* Recognized／Reference 必須寫明是治理層身分，不取代技術一致性版本資訊。  
* 過期、暫停、除名或只支援舊版時，對外聲明必須同步更新。

# 20\. Review and future governance｜檢討與後續治理

This v0.2-draft po  
20.1 Draft change record｜草案變更紀錄  
Added｜新增：正式 independent adopter 登錄前的 conflict disclosure、recusal、non-conflicted second review 與 pending-if-no-reviewer 機制。  
Changed｜變更：單一維護者不得在有利益衝突時自行完成 conformance／recognition／suspension／removal／appeal 判定。  
Compatibility｜相容性：不改變既有客觀 conformance requirements，但提高治理程序門檻；本草案正式發布前不得宣稱 v0.2 已生效。

# 21\. Completion test｜完成檢驗

* 任何規格變更都能找到公開 issue、決定、版本與 changelog。  
* 外部實作者能判斷某變更是否 breaking，以及如何遷移。  
* 棄用與移除不會無預警發生。  
* Early Implementer、formal adopter、first-party implementation 能被清楚區分。  
* Conformant 與 Recognized／Reference 永久分層。  
* 登錄、暫停、除名與申訴都有公開、可重現、非任意的程序；正式獨立採用者登錄前，利益衝突揭露、迴避與非衝突第二審查者機制已可實際執行。

