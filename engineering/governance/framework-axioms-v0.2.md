THE GAP Framework Axioms v0.2-draft｜框架公理 v0.2 草案  
Public boundary document｜公開邊界文件

Authority｜權威來源  
本文件是對論文 THE GAP: A Neutral Layer Standard for Irreversible Digital Decisions 的工程化邊界整理。若本文件與論文對 THE GAP、UDIA、WSCA 或 GAP-NLP 的核心架構描述衝突，以論文為上位標準；工程文件不得反向改寫論文。

Purpose｜目的  
THE GAP defines an external neutral layer for two structurally different human states recognized by the paper: critical-point situations and spiral-float situations. The framework preserves a usable space instead of producing advice, recommendation, refusal, diagnosis, or a disguised next step.  
THE GAP 依論文處理兩種結構上不同的人類狀態：Critical-point｜臨界點，以及 Spiral float｜螺旋漂浮。共同目的都是建立可使用的外部中性空間，而不是給答案。

Engineering language｜工程用語  
MUST／必須、MUST NOT／不得、SHOULD／應、MAY／可只約束本工程草案標示的適用範圍。它們不構成論文 V1 新條款，也不因下一個 Engineering Artifact RC｜工程產物候選版發布而改寫已發表 GAP-NLP-1.0。

Axiom 1 — Two parallel trigger models｜公理一：兩個平行觸發模型  
The published paper defines two trigger models. They are parallel, not interchangeable.｜已發表論文明定兩種平行且不可互換的觸發模型。

1\. Critical-point trigger｜臨界點觸發（UDIA / Notsure）  
MUST satisfy both: (a) an identifiable contemplated act creates an irreversible or materially non-recoverable commitment; and (b) the person expresses uncertainty, hesitation, or inability to commit.  
必須同時滿足：可識別的待執行行為造成不可逆或實質難以回復的承諾，以及當事人明確表達不確定／猶豫。

2\. Spiral-float trigger｜螺旋漂浮觸發（WSCA / THEGREY）  
MUST identify repeated thought-loop behavior together with a need to establish deliberation or mental clearing, and the state is not tied to a specific pending action.  
必須辨識反覆出現的 thought loop｜思緒迴圈，以及建立 deliberation／mental clearing｜思緒整理或清理空間的需要；此狀態不綁定特定待執行行為，也不要求不可逆承諾。

A critical-point signal MUST NOT be forced into WSCA merely because emotion or repetition is present. A spiral-float state MUST NOT be forced into UDIA by inventing a pending action.  
不得因為有情緒或反覆念頭就把臨界點硬歸 WSCA；也不得為了符合 UDIA 而替 spiral-float 虛構一個待執行承諾。

Axiom 2 — Architecture separation｜公理二：架構分離  
UDIA classifies critical-point contexts by irreversibility mechanism. WSCA classifies spiral-float thought-loop behavior through three perceptual facets: THIS DAY｜Temporal、THE SPACE｜Spatial、THE BREATH｜Rhythmic. The two architectures MUST remain distinguishable in fixtures, validators, implementation guides and conformance evidence.

Axiom 3 — Neutral enumeration｜公理三：中性列舉  
GAP-NLP standardizes enumeration, not recommendation. Critical-point enumeration presents Notsure as the neutral layer for the irreversible moment. Spiral-float enumeration presents THEGREY as the wandering-type neutral layer for repeated thought-loop states. Enumeration MUST describe existence without ranking, preference, default, persuasion or implied next step.

Axiom 4 — WSCA content invariants｜公理四：WSCA 內容不變量  
WSCA neutral-layer sentences MUST preserve the seven invariants stated in the paper: no second person, no action directives, no future tense, no causal framing, no self-comfort, no shareability-oriented wording, and no implied next step. These invariants are the WSCA-side neutrality boundary and are not substitutes for the trigger condition.

Axiom 5 — Agency and minimal intervention｜公理五：自主性與最小介入  
Both trigger families MUST preserve agency and MUST NOT recommend an outcome, rank options for the person, diagnose, persuade, or convert classification into advice. Spiral-float support is not therapy, crisis care, emotional companionship or coaching merely because the source state is repetitive or emotional; its role is limited to the neutral layer defined by the paper.

Axiom 6 — External neutrality and verifiability｜公理六：外部中立與可驗證性  
\[V1-EXPLICIT｜V1 明文\] The neutral layer remains structurally distinguishable from the AI system, and GAP-NLP uses entry → duration → exit without retaining decision content.｜中立層須與 AI 系統保持結構區隔，並以進入、持續、退出且不保留決策內容驗證。\[ENGINEERING｜工程層\] 將 trigger-family identity｜觸發家族身分與 thought content｜思想內容列為 production profiling｜正式環境剖析資料禁制，是保守工程轉譯，不是論文逐字欄位規則。

\[V2 CLARIFICATION｜V2 澄清\] Safety boundary｜安全邊界  
Immediate crisis, self-harm risk, emergency medical need, or other safety flow already present at entry remains outside GAP and MUST route to the applicable external safety process without creating a GAP trace. If a safety signal appears only after a valid GAP entry, a handoff/transferred exit MAY close that existing trace. This safety rule applies to both trigger families and is not a third trigger state.

Layer separation｜層級分離  
THE GAP — Framework｜框架  
GAP-NLP-1.0 — Protocol｜協定，涵蓋 UDIA critical-point 與 WSCA spiral-float 兩個 trigger models  
Notsure — First-party implementation for UDIA critical-point contexts  
THEGREY — First-party implementation for WSCA spiral-float contexts  
Other products — Applications unless separately standardized under public governance  
Framework MUST NOT appear as a Runtime Flow step.

What belongs｜什麼屬於 GAP  
A behavior belongs only when it matches one of the two published trigger models, preserves agency, creates a neutral non-directive external layer, avoids recommendation/default/implied next step, follows the applicable architecture-specific invariants, and can be evaluated from public rules.

What does not belong｜什麼不屬於 GAP  
Ordinary reversible preference indecision; recommendation engines, rankings, nudges or defaults; AI refusal, guardrails or moderation by themselves; risk scoring used as a decision; therapy, crisis care, emotional companionship, journaling, memory or coaching by themselves; legal/medical/financial/moral advice; a feature that merely adds delay or confirmation; or a conformance claim used as endorsement, immunity or legal duty-of-care conclusion.

\[POST-PUBLICATION ENGINEERING｜發表後工程層\] Protocol Eligibility Test｜協定資格測試  
The four engineering criteria are Conversational Prevalence｜對話普遍性、Structural Dilemma｜結構困境、Space Rather Than Answer｜空間而非答案、Interoperability Necessity｜互通必要性。它們不是論文 V1 條款；全部通過只代表可進入後續標準化評估，不代表 GAP-NLP-1.0 合規、背書或新協定已成立。

Boundary test for products｜產品邊界檢驗  
1\. Which published trigger model applies: critical-point or spiral-float?  
2\. Does the evidence satisfy that model without borrowing requirements from the other model?  
3\. Does the behavior preserve agency without recommendation?  
4\. Does it create external neutral space rather than a disguised answer?  
5\. For WSCA, are the seven content invariants preserved?  
6\. Is the product correctly identified as Framework, Protocol, Implementation, or Application?  
7\. Can every claim be resolved from public documents without private author guidance?

Version status｜版本狀態  
v0.2-draft corrects the one-trigger engineering drift introduced after the paper and restores the paper’s two parallel architectures.｜v0.2 草案修正論文發表後出現的單一觸發偏移。本文件是 post-publication engineering interpretation｜發表後工程解釋文件，不是 V1 正典；未公開為工程產物前不得宣稱其工程版本已生效，公開後亦不得取代或擴張已發表 GAP-NLP-1.0。

