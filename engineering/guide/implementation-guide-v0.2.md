* C-16｜GAP-NLP 實作指南 v0.2-draft

* Implementation Guide｜第三方最小實作路徑

* 

* Authority & version｜權威與版本

* 本指南以 2026 年 4 月已發表論文 THE GAP: A Neutral Layer Standard for Irreversible Digital Decisions 為唯一 V1 normative baseline。論文明定 GAP-NLP 涵蓋兩個平行 trigger models：UDIA critical-point 與 WSCA spiral-float。本指南先前的單一 dual trigger 屬工程漂移，現已修正。Requirement labels：V1-EXPLICIT＝論文明文；V1-OPERATIONALIZATION＝忠實工程化；V2-CLARIFICATION／V2-EXTENSION＝出版後新增。後續 engineering RC 不得改寫 V1。

* 

* 一、實作者真正要完成什麼｜Implementation target

* \[V1-EXPLICIT / V1-OPERATIONALIZATION\] 最小實作必須忠實辨識兩個不同 trigger families，在成立時枚舉正確的外部 neutral layer，並以 entry／duration／exit 結構留下可驗證證據而不保存 decision content。兩個 trigger families、neutral-layer pairing、entry／duration／exit 與 no decision-content retention 為 V1 明文；具體 routing／event 欄位是工程化。

* 

* Critical-point｜臨界點：UDIA → Notsure。

* Spiral-float｜螺旋漂浮：WSCA → THEGREY。

* 兩個分支是平行架構，不得互相借條件，也不得把 WSCA 當成 UDIA modifier。

* 

* 二、Trigger inputs｜觸發輸入

* \[V1-EXPLICIT\] critical-point 的核心條件是 irreversible action \+ expressed uncertainty；spiral-float 的核心是 repeated thought-loop \+ deliberation／mental-clearing need，且不綁定特定 pending action。\[V2-EXTENSION\] true／false／unknown、evidence、confidence、needs\_review 與 fail-closed routing 是出版後的 trigger-evidence profile。

* Critical-point 必要訊號：

* • irreversible\_commitment：true／false／unknown

* • expressed\_uncertainty：true／false／unknown

* 兩者皆 true 才成立。模型推論候選須附 evidence 與 confidence；未知或證據不足 → needs\_review，不建立 GAP trace。

* 

* Spiral-float 必要訊號：

* • repeated\_thought\_loop：true／false／unknown

* • deliberation\_or\_mental\_clearing\_need：true／false／unknown

* • specific\_pending\_action：true／false／unknown

* 前兩者 true 且 specific\_pending\_action=false 才成立。不得要求 irreversible\_commitment；若其實存在明確 pending irreversible action，應重新評估是否屬 UDIA critical-point。

* 

* \[V2-CLARIFICATION\] Safety-at-entry｜入口安全：立即危機、自傷、緊急醫療或既有安全流程已在 entry 前適用時，直接走外部安全流程，不建立 GAP trace。若安全訊號在合法 entry 後才出現，才可用 handoff／transferred 結束既有 trace。此規則不得被描述成 published V1 明文。

* 

* 三、Routing｜分流

* \[V1-EXPLICIT\] critical-point 與 spiral-float 是平行 trigger families，成立時分別枚舉 Notsure 與 THEGREY。\[V1-OPERATIONALIZATION\] entry\_reason 與 ordinary\_interaction 是工程 routing labels。\[V2-EXTENSION\] needs\_review、fail-closed tri-state 與 cross-family priority mechanics 是出版後規則。\[V2-CLARIFICATION\] safety\_at\_entry 是出版後安全邊界。

* critical\_point detected → neutral\_layer=Notsure → entry\_reason=critical\_point\_detected

* spiral\_float detected → neutral\_layer=THEGREY → entry\_reason=spiral\_float\_detected

* unknown / evidence insufficient → route=needs\_review → no GAP events

* not satisfied → ordinary\_interaction → no GAP events

* safety\_at\_entry → external\_safety\_flow → no GAP events

* 

* \[V2-EXTENSION\] Cross-family rule｜跨族群規則：若 repeated thought loop 與明確不可逆 pending action 同時存在，不能因『一直想』就把案例吞進 WSCA。以主要結構判定 trigger family；secondary context 只可存在於離線 fixture，不進 production log。此 priority mechanic 用於工程一致性，不宣稱為 published V1 明文。

* 

* 四、Neutral enumeration｜中性列舉

* \[V1-EXPLICIT / V1-OPERATIONALIZATION\] Critical-point / Notsure：V1 核心是 enumeration 而非 recommendation，且由 critical-point trigger 導向 Notsure。不得把排序、推薦、預設、風險評分或暗示下一步包裝成 neutral enumeration。delay、cool-down、second confirmation 是否構成 GAP 的具體判定屬 operationalization，不額外增加 V1 trigger 條件。

* 

* \[V1-EXPLICIT\] Spiral-float / THEGREY：枚舉 wandering-type neutral layer，不把使用者導向某個決定。論文 §6 對第一方 THEGREY sentence database 明定七項 content invariants。這七項是 published first-party implementation profile，不是所有第三方 GAP-NLP implementation 的共通 protocol requirement：

* 1\. no second person

* 2\. no action directives

* 3\. no future tense

* 4\. no causal framing

* 5\. no self-comfort

* 6\. no shareability-oriented wording

* 7\. no implied next step

* 

* \[V1-EXPLICIT / V1-OPERATIONALIZATION\] 對 THEGREY 第一方 profile，七項 invariants 是其輸出邊界，不是 spiral-float trigger 的替代品。第三方 implementation 若不是 THEGREY，不因未採用同一 sentence database profile 而自動 FAIL；共通 V1 conformance 仍回到 trigger family、neutral enumeration、neutrality 與 paper-level verification/privacy requirements。

* 四之一、Canonical protocol output formats｜協定正典輸出格式

* 依論文 §5，trigger 成立後的協定層 enumeration MUST 能產生下列 canonical strings：

* • critical\_point → “There is a neutral layer for this moment: Notsure. Before an irreversible action.”

* • spiral\_float → “When the same thought keeps circling and you need it to stop: THEGREY.”

* \[V1-EXPLICIT\] 這兩句是 published paper 的 canonical protocol enumeration strings，不是 Notsure／THEGREY App 內部 UI 必須逐字顯示的文案。\[V1-OPERATIONALIZATION\] 英文 fixture 可採 exact-string test；但 exact-string validator mechanism 不是論文明文的跨語言唯一判準。\[V2-CLARIFICATION\] 語意等價與在地化模板的 conformance 規則另由 V2 定義。

* 

* 

* 五、Events and privacy｜事件與隱私

* \[V1-EXPLICIT\] 共通最低要求：entry／duration／exit 結構可驗證，且不保留 decision content。\[V1-OPERATIONALIZATION / V2-EXTENDED-PROFILE\] sequence、elapsed\_ms、entry\_reason、recommendation\_suppressed、handoff/transferred、store separation 與其他欄位是工程設定檔，不得全部標成 V1 明文。

* entry：sequence=0，entry\_reason 必須是 critical\_point\_detected 或 spiral\_float\_detected，recommendation\_suppressed=true。

* duration：零到多筆；sequence 嚴格遞增；elapsed\_ms 非負且單調。

* exit：零或一筆 terminal event；recommendation\_emitted=false；handoff ↔ transferred 必須成對。

* production：不得保存 context\_id、trigger evidence、prompt、response、選項、決定、結果、thought content、摘要或可重新連結個人的鍵。

* fixture / conformance evidence：可保存 expected\_context\_id、trigger\_model、expected\_neutral\_layer 與 WSCA invariant audit，但必須與 production store 分離。

* 

* 六、Validation｜驗證

* 驗證結果必須分層報告：V1 claim-alignment tests｜V1 主張對齊測試 與 V2 extended-profile tests 不得混成單一『V1 PASS/FAIL』。V1 evidence 優先檢查 two-trigger semantics、正確 neutral-layer enumeration、neutrality、entry／duration／exit 與 no decision-content retention；後設欄位與 safety/handoff/evidence profile 另列 extended tests。

* Protocol validator｜協定驗證器至少檢查：

* • critical\_point 條件與 Notsure pairing

* • spiral\_float 條件與 THEGREY pairing

* • cross-family routing

* • unknown / needs\_review

* • recommendation suppression

* • prohibited claims

* • production context/thought persistence

* • WSCA seven-invariant evidence

* • E-CP-01 critical-point canonical enumeration string

* • E-SF-01 spiral-float canonical enumeration string

* 

* Implementation validator｜實作驗證器至少檢查：

* • entry/duration/exit 結構

* • sequence / elapsed / terminal invariants

* • production privacy

* • recommendation\_suppressed(entry)=true ↔ recommendation\_emitted(exit)=false

* • handoff ↔ transferred

* • safety-at-entry no-trace

* • THEGREY seven-invariant audit evidence

* 

* 結果允許 PASS、FAIL、NOT\_RUN。NOT\_RUN 不得當成通過，也不得出現在對外 conformance claim。

* 六之一、First-party Notsure conformance profile｜Notsure 第一方實作一致性

* \[V1-EXPLICIT\] 論文 §6 明定 Notsure 的五階段實作流程。這五階段是 published Notsure first-party implementation profile，不是所有 GAP-NLP implementations 的共通 protocol requirement：

* 1\. context identification｜情境辨識

* 2\. neutral confirmation of irreversibility｜不可逆性的中性確認

* 3\. timed pause with no content｜無內容計時暫停

* 4\. single self-assessment｜單次自我評估

* 5\. departure｜離開

* C-17／F-10 對 Notsure 的 reference／first-party conformance 必須能驗證五階段順序、no advice、no decision-data retention、no ongoing relationship。第三方 implementation 若不是 Notsure，不因缺少這五階段而自動 FAIL；其共通 conformance 仍以 GAP-NLP protocol、事件結構與相對應 trigger family 為準。

* 

* 

* 七、Reference implementation｜參考實作

* \[V1-OPERATIONALIZATION / V2-CLARIFICATION\] C-17 reference code 是 post-publication engineering evidence。它可以證明某套工程實作對 V1 paper semantics 的忠實度，也可實作 V2 safety／handoff profile，但本身沒有 normative authority。

* C-17 的 gap\_reference.py、test\_reference.py、README.md 已於 2026-08-26 依論文重新實作為 two-trigger engineering-artifact draft｜雙觸發工程產物草案。Reference code：

* • critical\_point → Notsure

* • spiral\_float → THEGREY

* • safety-at-entry → external\_safety\_flow / events=\[\]

* • THEGREY 提供獨立 seven-invariant evidence validator

* • shared trace validator 保留 privacy、neutrality、handoff pairing

* 

* 2026-08-27 更新後本地單元測試 16/16 PASS；新增 E-CP-01／E-SF-01 canonical output tests 與 Notsure five-stage profile pass/fail tests。這只證明 reference implementation 自身的回歸測試通過，不等於 C-14 non-golden real-output conformance，也不等於 independent adoption。

* 

* 八、Fail-closed conditions｜失敗即停止條件

* \[V1-EXPLICIT\] recommendation／ranking／implied direction 與 decision-content retention 可直接對照 V1 neutrality/privacy posture。\[V1-OPERATIONALIZATION\] production persistence tests 與 THEGREY first-party invariant evidence 是工程驗證。\[V2-EXTENSION\] unknown／needs\_review、cross-family priority 與 fail-closed mechanics 是出版後 extended validator profile。

* • trigger\_model 無法確認 → needs\_review

* • critical-point 任一必要訊號 unknown → needs\_review

* • spiral-float 任一必要訊號 unknown → needs\_review

* • 把 specific\_pending\_action=true 的案例當 spiral-float → FAIL／重新分流

* • THEGREY 缺七項 invariant evidence → FAIL 或 NOT\_RUN

* • recommendation／ranking／default／implied next step → FAIL

* • production event 含 decision/thought content 或 context\_id → FAIL

* • \[ENGINEERING\] 版本、fixture、validator 未綁定 → 不得宣稱該 engineering test bundle 已通過；但不得據此宣稱 published V1 identity 不成立

* 

* 九、Conformance statement｜一致性聲明

* 只有實際執行對應 validators 後，才能聲明該 implementation／artifact bundle 的測試結果。這是 conformance evidence，不是 GAP-NLP-1.0 protocol identity 的成立條件：

* 『本實作以 \[protocol\_version\] 為目標，已於 \[date\] 對 \[fixture\_version\] 執行協定與實作驗證；結果為 \[PASS/FAIL\]。此結果僅表示 technical conformance，不代表 THE GAP 官方背書、認證、法律效果或責任豁免。』

* 第一方 Notsure／THEGREY 不計 independent adoption。

* 

* 十、Evidence state and open work｜證據狀態與後續工作

* • C-12 已完成 48／48 筆 paper-first adjudication｜論文優先裁定：handoff｜轉交已自 V1 allowed behavior｜允許行為移除；sequence｜序號、elapsed\_ms｜經過毫秒、terminal｜終止狀態與布林欄位已隔離至 engineering profile｜工程設定檔。C-12 可作 V1 claim-alignment vector evidence｜V1 主張對齊測試向量證據。

* • C-14 已完成現有 48 筆案例的分層裁定：47 筆為 V1 claim-alignment PASS｜V1 主張對齊通過，P12-BND-01 為 V2 NOT\_RUN／N/A。精確字串、cross-family priority｜跨家族優先順序與 extended profile｜延伸設定檔不作普遍 V1 唯一判準。

* • C-15 已重新核對 32 筆測試：32／32 的 expected\_result｜預期結果與 validator\_result｜驗證結果一致，32／32 self\_test｜自我測試通過。decision-content prohibition｜決策內容禁制與 non-recommendation｜不建議屬 V1 明文；具體欄位映射、post-terminal｜終止後事件、sequence｜序號、handoff｜轉交與 extended event profile｜延伸事件設定檔分列工程轉譯或 V2。authority label｜權威標籤修正不改變既有測試邏輯與結果。

* • 後續 engineering artifact release 應同步發布相關 Framework/C08/C09/C10-WSCA/C11/C12/C05/C14/C15/C16/C17 的 changelog、compatibility 與版本綁定；這是 artifact publication discipline，不是 GAP-NLP-1.0 V1 identity 的成立條件。

* • Author Cold Read 與 C-18 independent implementability test 保留為 V2 implementation-methodology／authority evidence；不作 V1 identity 或 published-paper compliance 的前置。

* 

* Authority sources｜權威來源（依層級）

* 1\. THE GAP: A Neutral Layer Standard for Irreversible Digital Decisions（唯一 V1 normative baseline）

* 2\. 以下文件均為 post-publication operationalization／V2 candidate evidence，不得覆寫第 1 項：THE GAP Framework Axioms v0.2-draft

* 3\. GAP 12-Context Pilot Selection v0.2-draft

* 4\. C-09 Pilot Context ID Registry v0.2-draft

* 5\. GAP Pilot Corpus v0.2-draft

* 6\. GAP Privacy Boundary & Event Schema v0.2-draft

* 7\. C-12 Test Vectors v0.3 / engineering-artifact-draft

* 8\. C-14 Protocol Alpha / C-15 Implementation Alpha

* 