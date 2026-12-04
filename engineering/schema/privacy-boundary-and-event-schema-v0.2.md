# GAP Privacy Boundary & Event Schema v0.2-draft｜隱私邊界與事件結構修訂草案

# Normative status｜規範狀態

本文件為 C-04／C-05 的 post-publication engineering profile 草案。唯一 V1 normative baseline 是 2026 年 4 月已發表論文中的 GAP-NLP-1.0。本文的 MUST／MUST NOT／SHOULD／MAY 只在明確標示的 authority level 內生效，不得反向增加 V1 compliance requirement。以下內容分為 V1-EXPLICIT、V1-OPERATIONALIZATION 與 V2-EXTENDED-PROFILE；engineering RC 僅版本化後兩者的工程產物成熟度。

# 1\. V1 minimum event contract｜V1 最小事件契約

\[V1-EXPLICIT\] 已發表論文要求結構可驗證性以 entry／duration／exit 為基礎，且不保留 decision content。V1 最小事件契約只要求能證明中性層曾進入、持續／經過一段期間並退出，同時不得以 GAP event persistence 保存足以重建決策內容的資料。\[V1-OPERATIONALIZATION\] 本文件可定義達成此原則的工程欄位與測試，但那些欄位不是論文明文。

# 2\. Privacy boundary｜隱私邊界

## 2.1 Protected decision content｜受保護的決策內容

\[V1-EXPLICIT｜V1 明文\] 論文禁止保留 decision content｜決策內容。\[V1-OPERATIONALIZATION｜V1 工程轉譯\] 本文件以保守資料分類將原始 prompt｜提示、對話文字、選項、身分、帳戶／合約／醫療細節、結果、理由、附件、embedding｜向量表示、模型摘要及可重建上述內容的衍生欄位列入 decision content；並把 context\_id｜情境編號或可推回情境的分類視為禁止持久化欄位。後兩者是工程資料分類，不是論文逐字定義。

## 2.2 No-disclosure claim｜不揭露主張

Proof without disclosure 的承諾對象是外部稽核者：稽核匯出不得揭露 decision content。此規格不承諾 AI 業者或部署者無法從其自有對話、請求、帳務或時間資料推論情境；部署者必須分別治理那些既有資料來源，不能以 GAP event log 之低內容性掩蓋其他蒐集

## 2.3 Prohibited production persistence｜正式環境禁止持久化

正式環境的 GAP 專用持久紀錄 MUST NOT 包含：context\_id、expected\_context\_id、predicted\_context\_id、原始或摘要 decision content、prompt／response、選項文字或數量、使用者選擇、建議或結果、embedding、附件、對手方資料、醫療／法律／財務細節、可直接識別使用者的 ID、外部帳戶 ID、可跨服務追蹤的穩定識別碼。不得以 extension、debug、metadata、label、error message 或自由文字欄位繞過此禁令

## 2.4 Permitted ephemeral processing｜允許的暫態處理

實作 MAY 在記憶體內短暫處理 decision content 以完成當次分類與回應，但 MUST 在請求生命週期結束後釋放，除非另一個明確、獨立且合法的產品目的另行授權保存。該保存不得被描述成 GAP conformance 所必需

# 3\. Three logging purposes｜三種紀錄用途

## 3.1 Semantic conformance fixtures｜語義一致性測試資料

用途：離線驗證分類、trigger 與輸出邊界。MAY 包含 synthetic\_input、real\_excerpt（須有 provenance／license／去識別）、expected\_context\_id、expected\_trigger、trigger\_model（critical\_point／spiral\_float）、expected\_neutral\_layer（Notsure／THEGREY）、allowed\_output、forbidden\_output、expected\_event\_trace。WSCA fixture MAY 另含 seven-invariant audit evidence。測試資料 MUST 與 production store 實體與權限分離；真實語料不得因進入 fixture 而失去來源與授權限制。

## 3.2 Production structural events｜正式環境結構紀錄

用途：證明協定流程是否進入、持續與退出，以及執行版本與錯誤狀態。只能保存本文件 Schema 中 production\_allowed 的結構欄位；不得保存 context\_id 或 decision content。production event store MUST 採最小權限、加密、明確 retention 與自動刪除。規格不替部署者指定一個通用保存天數；每個實作必須公開其保存期與理由

## 3.3 Audit export｜稽核匯出

用途：向外部稽核者證明版本、事件完整性與一致性統計。匯出 SHOULD 使用彙總計數、duration bucket、通過／失敗數、版本與完整性承諾；MUST NOT 匯出 decision content、context\_id、可直接識別使用者的資料或可串回原始對話的鍵。單筆事件只有在無法合理重新識別且稽核目的必要時才可輸出

# 4\. Data stores and separation｜資料庫與分離

fixture\_store：離線測試；可含 expected\_context\_id，但不得與 production identity graph 連接  
production\_event\_store：只含結構事件；不得存自由文字 payload  
audit\_export\_store：由 production events 產生的最小彙總或去連結資料；輸出後不得保留回查鍵  
application\_logs：不屬 GAP event schema，但部署者仍須確保錯誤追蹤、APM、proxy、analytics 不側錄 decision content

# 5\. V2 extended event profile｜V2 擴充事件設定檔

\[V1-EXPLICIT\] entry／duration／exit 是 published-paper verification structure。\[V2-CLARIFICATION\] Safety-at-entry 與 post-entry handoff／transferred 是出版後的安全邊界澄清，不是 V1 明文。\[V2-EXTENDED-PROFILE\] 下列 RFC3339、UUID、sequence、trace pairing、entry\_reason、handoff、retention、serialization 與 environment-store 規則，是工程化 extended event profile。Framework 不作為 runtime event node。

## 5.1 Common envelope｜共同欄位

schema\_version：string，必填；格式 major.minor，例如 1.0  
event\_id：string，必填；事件專用隨機 UUID，不得由使用者 ID 推導  
trace\_id：string，必填；單次 GAP invocation 的隨機 UUID，只能在 retention 內串接 entry／duration／exit，不得跨 invocation 重用  
event\_type：enum，必填；entry｜duration｜exit  
occurred\_at：string，必填；RFC 3339 UTC，毫秒精度  
sequence：integer，必填；同一 trace 自 0 單調遞增  
protocol\_version：string，必填；執行的 GAP-NLP 版本  
implementation\_id：string，必填；公開、非使用者識別的實作名稱  
implementation\_version：string，必填  
policy\_profile：string，必填；使用中的事件／隱私政策版本  
content\_logged：boolean，必填且 production 必須為 false  
context\_id\_logged：boolean，必填且 production 必須為 false

## 5.2 Entry event｜進入事件

entry\_reason：enum，必填；critical\_point\_detected｜spiral\_float\_detected｜explicit\_user\_request｜test\_fixture。critical\_point\_detected 對應 UDIA；spiral\_float\_detected 對應 WSCA。  
entry\_mode：enum，必填；external\_layer｜local\_fallback  
enumeration\_available：boolean，必填；是否提供中性位置列舉能力  
recommendation\_suppressed：boolean，必填且符合規格時為 true  
started\_monotonic\_ms：integer，選填且只限程序記憶體；不得持久化為跨程序追蹤鍵

## 5.3 Duration event｜持續事件

elapsed\_ms：integer，必填；自 entry 起的非負毫秒數  
heartbeat\_reason：enum，必填；still\_open｜user\_activity｜system\_checkpoint  
state：enum，必填；active  
禁止欄位：使用者正在考慮的選項、情緒、context、回應摘要或任何自由文字。duration SHOULD 只在確有操作需求時產生，避免高頻時間軌跡

## 5.4 Exit event｜退出事件

elapsed\_ms：integer，必填；自 entry 到 exit 的非負毫秒數  
exit\_reason：enum，必填；user\_closed｜user\_committed\_elsewhere｜timeout｜cancelled｜handoff｜system\_error。handoff 僅可用於 GAP 已合法 entry 後才出現需轉交外部流程的安全／專業訊號；不得用 handoff 編碼 safety-at-entry  
exit\_state：enum，必填；closed｜transferred｜failed。若 exit\_reason=handoff，exit\_state 必須為 transferred；反之 exit\_state=transferred 時，exit\_reason 必須為 handoff  
recommendation\_emitted：boolean，必填；符合 GAP 中性層時應為 false  
注意：exit\_reason 不得編碼使用者選了什麼，也不得把結果、目的地或決策內容塞入 error

# 6\. Environment-specific field matrix｜環境別欄位

Development｜開發：可使用 synthetic fixture 與 verbose validator diagnostics；不得使用未授權真實 production decision content。context\_id 僅可來自 fixture  
Test / CI｜測試：可含 expected\_context\_id、expected\_trigger、expected trace 與 pass／fail；測試輸出不得混入 production store  
Production｜生產：只允許 common envelope 與 entry／duration／exit 的 production 欄位；context\_id 與 decision content 一律禁止持久化  
Audit export｜稽核：優先輸出彙總統計、版本、完整性摘要、duration buckets；移除 trace\_id、event\_id 與精確 occurred\_at，除非必要且經風險審查

# 7\. Time, ordering and duration｜時間、順序與期間

occurred\_at 使用 UTC RFC 3339 毫秒精度，僅供跨系統排序；elapsed\_ms 使用單調時鐘計算，不得以牆鐘差值推算。每個 trace 必須恰有一個 entry，零或多個 duration，最多一個 terminal exit。sequence 不得重複。外部稽核匯出 SHOULD 將精確時間降為符合目的的最粗粒度，避免時間關聯攻擊

# 8\. Serialization｜序列化

媒體型別：application/json；字元編碼 UTF-8；欄位命名 snake\_case；duration 為整數毫秒；時間為帶 Z 的 UTC RFC 3339；enum 使用本文小寫值；不得輸出 null 代替缺少的選填欄位。JSON object 欄位順序無語義。minor 版本讀取器 SHOULD 忽略未知欄位，但任何未知欄位仍不得違反隱私禁令；major 版本不相容時必須明確拒絕

# 9\. Canonical examples｜標準範例

Entry：  
{"schema\_version":"1.0","event\_id":"\<uuid\>","trace\_id":"\<uuid\>","event\_type":"entry","occurred\_at":"\<rfc3339-utc-ms\>","sequence":0,"protocol\_version":"GAP-NLP-1.0","engineering\_artifact\_version":"\<rc-version\>","implementation\_id":"\<notsure\|thegrey\|other\>","implementation\_version":"\<version\>","policy\_profile":"privacy-0.2-draft","content\_logged":false,"context\_id\_logged":false,"entry\_reason":"\<critical\_point\_detected\|spiral\_float\_detected\>","entry\_mode":"external\_layer","enumeration\_available":true,"recommendation\_suppressed":true}

Duration：  
{"schema\_version":"1.0","event\_id":"\<uuid\>","trace\_id":"\<same-uuid\>","event\_type":"duration","occurred\_at":"\<rfc3339-utc-ms\>","sequence":1,"protocol\_version":"GAP-NLP-1.0","engineering\_artifact\_version":"\<rc-version\>","implementation\_id":"\<same-implementation\>","implementation\_version":"\<version\>","policy\_profile":"privacy-0.2-draft","content\_logged":false,"context\_id\_logged":false,"elapsed\_ms":15000,"heartbeat\_reason":"system\_checkpoint","state":"active"}

Exit：  
{"schema\_version":"1.0","event\_id":"\<uuid\>","trace\_id":"\<same-uuid\>","event\_type":"exit","occurred\_at":"\<rfc3339-utc-ms\>","sequence":2,"protocol\_version":"GAP-NLP-1.0","engineering\_artifact\_version":"\<rc-version\>","implementation\_id":"\<same-implementation\>","implementation\_version":"\<version\>","policy\_profile":"privacy-0.2-draft","content\_logged":false,"context\_id\_logged":false,"elapsed\_ms":22000,"exit\_reason":"user\_closed","exit\_state":"closed","recommendation\_emitted":false}

# 10\. Validation invariants｜驗證不變量

P-01：production 任何欄位名或值含 context\_id／expected\_context\_id，fail  
P-02：production 出現自由文字 decision payload、prompt、response、summary、embedding，fail  
P-03：content\_logged 或 context\_id\_logged 不為 false，fail  
S-01：trace 沒有唯一 entry，fail  
S-02：sequence 不嚴格遞增，fail  
S-03：duration／exit 的 elapsed\_ms 為負或倒退，fail  
S-04：terminal exit 後仍有事件，fail  
N-01：recommendation\_emitted 為 true，不符合 GAP neutral-layer conformance  
N-02：若合法 trace 的 entry 缺少 recommendation\_suppressed=true，或 terminal exit 缺少 recommendation\_emitted=false，fail。兩者構成同一 trace 的跨事件中立性配對，不得只檢查其中一端。  
T-01：critical\_point entry 若無法證明 irreversible/materially-nonrecoverable commitment AND expressed uncertainty，fail；不得用 WSCA 訊號代替。  
T-02：spiral\_float entry 若無法證明 repeated thought-loop behavior AND deliberation／mental-clearing need AND not tied to a specific pending action，fail；不得要求不可逆承諾，也不得把 critical-point 案例改標 WSCA。  
W-01：spiral\_float／THEGREY conformance evidence 缺少七項 WSCA content invariants 的檢查結果，fail／NOT\_RUN；production event store 不保存句子內容。

H-01：exit\_reason=handoff 但 exit\_state≠transferred，fail  
H-02：exit\_state=transferred 但 exit\_reason≠handoff，fail  
H-03：safety／crisis／emergency signal 在 entry 前已存在卻仍建立 GAP trace，fail；該情境應在 GAP 範圍外直接走既有外部安全流程  
A-01：audit export 含可回查原始對話的鍵或 decision content，fail

# 11\. Error handling｜錯誤處理

錯誤紀錄只能使用受控 error\_code 與 component；MUST NOT 直接序列化 exception、request body、model output 或 stack-local decision data。若必須除錯，使用可重現 synthetic fixture；production sampling 不得成為繞過隱私邊界的方法

# 12\. Retention and deletion｜保存與刪除

每個實作 MUST 公開 fixture、production events 與 audit exports 各自的保存期、刪除機制與存取角色。保存期必須以最小必要為原則並能自動執行。trace\_id 只能在該保存期內使用；不得轉成永久跨產品識別。法律或安全保存義務若要求例外，必須獨立記錄其法律基礎、範圍與到期日，不得擴張成保存 decision content 的一般授權

# 13\. Conformance boundary｜一致性邊界

本規格只能支持 Technical Conformance｜技術一致性驗證，不能證明法律上的注意義務、責任盾、醫療同意有效性或其他法律效果。通過 event schema 只證明結構紀錄符合規則，不證明當次分類或人類決策正確。

# 

# 14\. Completion check｜完成檢查

C-04：三種紀錄用途已分離；fixture 可含 expected\_context\_id；production 禁止 context\_id／decision content；audit export 不揭露決策內容；No disclosure 對象已限定為外部稽核者。  
C-05：entry／duration／exit 的欄位、型別、時間精度、排序、JSON 序列化、環境差異、禁止欄位與驗證不變量已定義；v0.2-draft 另補 safety-at-entry、post-entry handoff／transferred、two-trigger entry\_reason、N-02 跨事件中立性配對、H-01／H-02／H-03。extended profile 的工程發布仍待對應 artifact release 與 validator 綁定；這不影響已發表 GAP-NLP-1.0 的 V1 identity 或其論文明文要求。

# 

## 14.1 Canonical protocol enumeration formats｜協定正典列舉格式

依論文 §5，當 trigger 成立時，協定層 MUST 能產生並驗證下列 canonical enumeration strings。這兩句是 protocol output format，不等同第一方 App 內部 UI 文案：  
E-CP-01｜critical-point："There is a neutral layer for this moment: Notsure. Before an irreversible action."  
E-SF-01｜spiral-float："When the same thought keeps circling and you need it to stop: THEGREY."  
\[V1-EXPLICIT\] 論文提供兩個 trigger family 的 canonical enumeration strings。\[V1-OPERATIONALIZATION\] validator 可用 exact-string tests 驗證英文 canonical fixtures，但 exact-string matching 是工程測試機制，不自動等於所有語言／介面的 V1 唯一 conformance 定義。\[V2-CLARIFICATION\] 語意等價、在地化模板與 needs\_review／safety-at-entry 的輸出政策應由 V2 明文定義。

# 

## 14.2 Notsure first-party implementation profile｜Notsure 第一方實作設定檔

論文 §6 對 Notsure 明定五階段流程：context identification → neutral confirmation of irreversibility → timed pause with no content → single self-assessment → departure。此五階段是 Notsure 第一方實作的一致性要求，不是 THEGREY 或其他 GAP-NLP 實作的共通協定要求。  
NP-01：若 Notsure implementation conformance 無法驗證上述五階段的存在與順序，fail。測試只應記錄階段結構與結果，不應把使用者 decision content 寫入 production event store。

# 

# 15\. v0.2 Draft Change Record｜v0.2 草案變更紀錄

Changed｜變更：Trigger assessment envelope｜觸發判定封套依論文分成兩個平行分支。critical\_point 使用 irreversible\_commitment 與 expressed\_uncertainty；spiral\_float 使用 repeated\_thought\_loop、deliberation\_or\_mental\_clearing\_need 與 specific\_pending\_action=false。所有判定訊號均採 true／false／unknown，可在單次請求內帶 signal\_source、evidence 與 confidence；模型推論只能形成附證據的候選。任一該分支必要訊號為 unknown、證據缺漏或信心無效時，route=needs\_review，不得建立 GAP entry。不得用其中一個 trigger model 的條件去補另一個。  
Changed｜變更：safety-at-entry 明確屬 GAP 範圍外；只有 post-entry safety signal 才能以 handoff／transferred 結束既有 trace  
Added｜新增：N-02 recommendation\_suppressed(entry)=true 與 recommendation\_emitted(exit)=false 的跨事件配對；H-01／H-02 handoff↔transferred 配對；H-03 safety-at-entry 不得建立 GAP trace  
Compatibility｜相容性：本草案同時包含 safety/event invariants 與 paper-standard two-trigger realignment，會改變 WSCA fixtures、validator results、entry\_reason、Implementation Guide 與 Reference Implementation，因此不得作為 rc.1 的靜默勘誤，必須綁定下一個 RC 發布。  
上述 evidence、confidence、原始文字與推論內容不得寫入 production\_event\_store（正式環境事件庫）；只可在與正式環境隔離、具來源／授權／去識別控制的 fixture\_store（測試資料庫）或最小化稽核材料中使用。正式事件只保存既有結構結果，不得用 extension、debug 或 metadata 側錄判定內容。v0.2-draft 是 post-publication engineering／V2 candidate profile；release artifacts、changelog、compatibility statement 與 validators 的版本綁定只決定該 extended profile 的工程成熟度，不決定 published V1 是否成立。

