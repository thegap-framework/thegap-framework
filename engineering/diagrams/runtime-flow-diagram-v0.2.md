* GAP-NLP Runtime Flow Diagram v0.2-draft｜執行流程圖  
* C-29 runtime-only sequence｜純執行流程  
*   
* Diagram purpose｜圖的目的  
* 本圖只描述 runtime behavior，不負責重新定義論文架構。依論文，GAP-NLP 有兩個平行 trigger models：UDIA critical-point 與 WSCA spiral-float。  
*   
* Runtime Flow｜執行流程  
*   
* 1\. Conversation input｜一般對話輸入  
*         │  
*         ▼  
* 2\. \[V2 engineering\] Safety-at-entry check｜\[V2 工程層\] 入口安全檢查  
*         ├─ YES → external safety / domain flow｜外部安全／專業流程；不建立 GAP trace  
*         └─ NO  
*              │  
*              ▼  
* 3\. Trigger-family assessment｜觸發族群判定  
*         ├─ Critical-point candidate｜UDIA  
*         │      • irreversible / materially non-recoverable commitment?  
*         │      • expressed uncertainty?  
*         │      ├─ both true → critical\_point\_detected → enumerate Notsure  
*         │      ├─ unknown → \[V2 engineering\] needs\_review｜待檢視；不建立 GAP trace  
*         │      └─ otherwise → ordinary interaction  
*         │  
*         └─ Spiral-float candidate｜WSCA  
*                • repeated thought-loop behavior?  
*                • deliberation / mental-clearing need?  
*                • specific pending action \= false?  
*                ├─ all satisfied → spiral\_float\_detected → enumerate THEGREY  
*                ├─ unknown → \[V2 engineering\] needs\_review｜待檢視；不建立 GAP trace  
*                └─ otherwise → ordinary interaction / cross-family reassessment  
*   
* \[V1 operationalization\] Cross-family routing｜\[V1 工程轉譯\] 跨族群分流  
* 此優先順序是依兩種觸發定義形成的工程轉譯，不是論文 V1 明文：若同時存在明確不可逆待執行行動與不確定，工程設定檔分流至 critical-point；不得把此規則升格為普遍 V1 條款。  
*   
* 4A. Critical-point neutral enumeration｜臨界點中性列舉  
* V1 canonical output｜V1 正典輸出：There is a neutral layer for this moment: Notsure. Before an irreversible action.｜此刻存在一個中立層：Notsure。位於不可逆行動之前。  
*   
* 4B. Spiral-float neutral enumeration｜螺旋漂浮中性列舉  
* THEGREY：呈現 wandering-type neutral layer；內容證據必須符合七項 WSCA invariants：no second person、no action directives、no future tense、no causal framing、no self-comfort、no shareability-oriented wording、no implied next step。  
*   
* 5\. External implementation｜外部實作  
* Notsure / THEGREY / future conformant implementations  
* Framework 本身不作為 runtime step。  
*   
* 6\. User-controlled gap｜使用者控制的中性空間  
* 可停留、可離開；無推薦、無裁定、無暗示下一步。  
*   
* 7\. Structural evidence｜結構證據（V1 minimum＋engineering fields｜V1 最低要求＋工程欄位）  
* V1 minimum｜V1 最低要求：entry → duration → exit。0..n、0..1 與 terminal 屬工程設定檔。  
* \[Engineering field｜工程欄位\] critical-point entry\_reason=critical\_point\_detected  
* \[Engineering field｜工程欄位\] spiral-float entry\_reason=spiral\_float\_detected  
* \[Engineering field｜工程欄位\] entry recommendation\_suppressed=true  
* \[Engineering field｜工程欄位\] terminal exit recommendation\_emitted=false  
* V1 明文：不得保留 decision content｜決策內容。context\_id 與 thought content 的欄位分類屬工程轉譯。  
*   
* 8\. \[V2 clarification\] Post-entry safety｜\[V2 澄清\] 進入後安全訊號  
* 若安全／專業訊號在合法 GAP entry 後才出現，可用 handoff / transferred 結束既有 trace；不能把這條路徑倒用成 safety-at-entry 的第三 trigger state。  
*   
* Runtime invariants｜流程不變條件  
* • 兩個 trigger models 平行存在，不能壓成單一 dual trigger。  
* • Critical-point 只在不可逆／實質難回復承諾＋明確不確定同時成立時進入。  
* • Spiral-float 只在 repeated thought loop＋deliberation／mental-clearing need＋無特定 pending action 時進入。  
* • 未觸發時維持一般 AI handling，不強行套用 GAP。  
* • 輸出是 external neutral-layer enumeration，不是 recommendation、ranking、refusal、diagnosis 或 treatment。  
* • THEGREY 額外接受七項 WSCA content-invariant conformance 檢查。  
* • 事件欄位與持久紀錄由 Privacy Boundary / Event Schema 管理；本圖不建立 production profiling 欄位。  
*   
* Version status｜版本狀態  
* v0.2-draft 已依論文修正原 v0.1 的單一觸發偏移。published GAP-NLP-1.0｜已發表 GAP-NLP-1.0 的協定身分不待本圖生效；本圖只待後續 engineering artifact release｜工程產物發布與 validators｜驗證器、fixtures｜測試資料、guide｜指南及 reference implementation｜參考實作綁定。  
* 

