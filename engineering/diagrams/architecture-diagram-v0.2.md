# THE GAP Architecture Diagram v0.2-draft｜架構圖

## C-29 public architecture identity map｜公開架構身分圖

# Diagram purpose｜圖的目的

This figure describes public architectural identities and relationships. It is NOT an execution sequence.

本圖描述公開架構中的身分與關係，不代表執行順序。

# Architecture Diagram｜架構圖

┌──────────────────────────────────────────────────────────┐  
│ THE GAP Framework｜框架                                 │  
│ 論文明定的外部中立層、兩種觸發與結構事件                │  
│ 工程分類不得反向定義或擴張 V1                           │  
└──────────────────────────┬───────────────────────────────┘  
                           │ governs / constrains  
                           ▼  
┌──────────────────────────────────────────────────────────┐  
│ GAP-NLP-1.0｜Protocol 協定                               │  
│ 兩個平行 trigger models＋共通列舉／事件介面              │  
│ 協定身分：published GAP-NLP-1.0；工程產物另行版本化      │  
└───────────────┬───────────────────────┬──────────────────┘  
                │ implements            │ implements  
                ▼                       ▼  
┌──────────────────────────┐  ┌───────────────────────────┐  
│ Notsure                  │  │ THEGREY                   │  
│ UDIA / critical-point    │  │ WSCA / spiral-float      │  
│ First-party Implementation│  │ First-party Implementation│  
└──────────────────────────┘  └───────────────────────────┘  
                │  
                │ paper-aligned implementation path  
                ▼  
┌──────────────────────────────────────────────────────────┐  
│ Third-party Conformant Implementations                   │  
│ 依已發表論文實作；validator／registry 僅提供後續證據     │  
│ Conformance ≠ Endorsement                                │  
└──────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────┐  
│ Applications｜應用（工程／V2 分類）                     │  
│ 非論文 V1 身分；Eligibility Test 僅屬後續工程分類，      │  
│ 不得據此改寫已發表 GAP-NLP-1.0                           │  
└──────────────────────────────────────────────────────────┘

Paper alignment｜論文對齊：GAP-NLP 依論文同時承接兩個平行架構：UDIA critical-point → Notsure；WSCA spiral-float → THEGREY。兩者不是單一 trigger 的 modifier 關係。

# Reading rules｜讀圖規則

* THE GAP 是 Framework｜框架，不是 Runtime Flow｜執行流程的一站；Framework Axioms｜框架公理與 Protocol Eligibility Test｜協定資格測試均屬後續工程轉譯。  
* GAP-NLP-1.0 是目前唯一成立的 Protocol。  
* Notsure 與 THEGREY 是第一方實作，不是兩個新協定。  
* 其他產品預設為 Application。  
* Conformant Implementation 與 Recognized / Reference Implementation 分層。  
* Protocol Candidate 僅存在內部研究文件，不出現在公開架構圖。

