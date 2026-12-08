# Context files — 16 additional languages

These files provide the specification contexts of `udia-v1.json` (82 contexts) and `wsca-v1.json` (90 contexts) in 16 more languages. Together with the existing English and Traditional Chinese (`zh-Hant`) files, the specification is available in 18 languages.

## Normative status

**The English JSON specification files are the normative source.** These context files are translations of their specification fields. Where a translation and the English file differ, the English file governs. The published paper is contextual reference only.

## Layout

```
contexts/udia/contexts_<locale>.json   # 82 contexts each
contexts/wsca/contexts_<locale>.json   # 90 contexts each
```

Locales: `ja`, `ko`, `es`, `fr`, `de`, `it`, `pt-BR`, `ru`, `nl`, `sv`, `nb`, `da`, `pl`, `cs`, `tr`, `ar`

Each file keeps the same context IDs, the same order and the same field structure as its English source.

## What is translated

| Architecture | Translated fields | Kept as in the English source |
|---|---|---|
| UDIA | `layerName`, `groupName`, `title`, `irreversibilityNote` | `id`, `layer`, `group`, `_meta.neutral_layer_protocol`, product and protocol names, the fixed enumeration output |
| WSCA | `perceptualAxis`, `contextNote` | `id`, `facet`, `facetName`, `_meta.contentInvariants`, product and protocol names, the fixed enumeration output |

Product and protocol names (THEGREY, Notsure, GAP-NLP-1.0, WSCA, UDIA, THIS DAY, THE SPACE, THE BREATH) are not translated. The enumeration outputs stay in English in every file.

## Source and provenance

Every file's `_meta.translation` block records:

- the source file, pinned commit (`fcb2df652ff48aa64d96e716c9d93a3d2711e6b6`) and SHA-256 of the English source
  - `udia-v1.json`: `664394e727469a4d7804f8302c53b5fe9a53675916205794ed8523410b675bf2`
  - `wsca-v1.json`: `50836fe42208a138610fc663a83dc25002a55a0147ff279d993a882a021c7f7e`
- the translated and untranslated fields
- the translation method and review status

## Translation method and review

- Machine translation of the specification fields by Claude (Anthropic), 2026-12-04.
- No product copy from notsure.app or thegrey.app was used.
- Automated checks on every file: complete and unique ID set, field order and types, no empty fields, product and protocol names kept, numbers kept, enumeration output unchanged, and no overlap with product-site copy.
- Field review: PASS (GPT, 2026-12-04).
- **Native-speaker review: not performed.** Corrections from native speakers are welcome as issues or pull requests.

## Known issue: Traditional Chinese source file (KI-12)

`udia-v1.zh-Hant.json` is part of the published V1 specification and is kept as published. It uses some terms that are not standard Taiwan usage: 數據 (30 occurrences, including the Layer 1 name 數據終結性) where Taiwan usage is 資料, and 用戶 (1 occurrence) where Taiwan usage is 使用者. This is a language-editing issue, not a change in meaning. The file will not be edited in this version; the terms are scheduled for correction in the next specification revision. The English JSON files remain the normative source.

## License

CC BY 4.0, the same as the specification.
