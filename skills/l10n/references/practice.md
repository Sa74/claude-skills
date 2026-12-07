# Worked examples and practice notes

Read only when a command points here: good and bad examples, working with other agents, RTL readiness, translation memory.

## Good vs. Bad Examples

### Audio Device Error

| Locale | Bad | Good | Why |
|---|---|---|---|
| `ta_IN` | "ஆடியோ டிவைஸ் எர்ரர்: டைம்அவுட்" | "ஒலிச்சாதனப் பிழை: நேரமுடிவு" | Bad is entirely transliterated English. |
| `de_DE` | "Audio Gerät Fehler: Zeit Überschreitung" | "Audiogerätefehler: Zeitüberschreitung" | Compounds must not be split. |
| `es_ES` | "Verifica tus conexiones" | "Verifique sus conexiones" | Bad uses informal tú; system UI requires usted. |

### Permission Dialog

| Locale | Bad | Good | Why |
|---|---|---|---|
| `ta_IN` | "[App] மைக்ரோஃபோனை access செய்ய want ஆகிறது" | "[App] ஒலிவாங்கியை அணுக விரும்புகிறது" | Bad is Tamil-English code-mixing. |
| `de_DE` | "[App] möchte das Mikro benutzen" | "[App] möchte auf das Mikrofon zugreifen" | "Mikro" is informal. System dialogs need full form. |
| `es_ES` | "[App] quiere usar el micrófono" | "[App] desea acceder al micrófono" | "quiere" is too casual for a permission dialog. |

### Device Pluralization (.stringsdict)

| Locale | Bad | Good | Why |
|---|---|---|---|
| `ta_IN` | "%d ஒலிச்சாதனங்கள் இணைக்கப்பட்டன" | "%d சாதனங்கள் இணைக்கப்பட்டன" | Source says "device" not "audio device." Use base term சாதனம்/சாதனங்கள். |
| `ta_IN` | "%d ஒலிச்சாதனம் இணைக்கப்பட்டது" | "%d சாதனம் இணைக்கப்பட்டது" | Same rule in singular — no compound inflation. |

### Menu Items

| Locale | Bad | Good | Why |
|---|---|---|---|
| `ta_IN` | "ஃபைலை சேவ் செய்" | "கோப்பைச் சேமி" | Bad uses transliterated "file" and "save." Good uses pure Tamil with correct sandhi. |
| `en_GB` | "Customize Audio Settings" | "Customise Audio Settings" | -ize → -ise for British English. |
| `de_CH` | (ß elsewhere in app) | (ss used consistently) | `de_CH` must never use ß anywhere. |

---

## Integration Rules

### With UI Engineering Agents

- Require `context` and `surface` metadata for every `NSLocalizedString` call.
- If context is missing, return `blocked` status — do not guess context.
- Never hardcode user-facing strings outside `.strings` files.

### With Audio Engineering Agents

- Audio-domain terms use the Audio Engineering glossary above.
- Signal-path identifiers, plugin IDs, and AudioUnit component names are never translated.

### With System/Kernel Agents

- Kernel-level and daemon-level log messages are not localized.
- System-level UI (permission dialogs) must match Apple's established phrasing where it exists.

### With QA/Test Agents

- QA can request a `validate` operation to run all quality checks on a string table.
- QA can request pseudo-localization (zz_ZZ locale, strings padded by 30%) for layout testing.

---

## RTL/LTR Future Readiness

No currently supported locale uses RTL, but the architecture must be ready for Arabic, Hebrew, Urdu:

- Store all `.strings` values as Unicode with no embedded directional overrides.
- Never hardcode LTR-specific punctuation patterns.
- UI layer must use leading/trailing constraints, never left/right. Flag any string that assumes LTR.

---

## Translation Memory Strategy

### Structure

```
translation_memory/
├── v1.0.0/          (full snapshot per locale as .tmx)
├── v1.1.0/          (incremental — only changed/new segments)
├── v2.0.0/          (full snapshot + migration notes)
└── current/         (symlink → latest release branch)
```

### Match Rules

| Match Type | Action |
|---|---|
| 100% exact match (same context) | Reuse unless glossary updated since entry was created. |
| 100% match (different context) | Review — "Cancel" in an alert may differ from "Cancel" as a button. |
| Fuzzy match (≥75%) | Present suggestion for review. May accept, modify, or reject. |
| No match (<75%) | Translate from scratch. Add result to TM. |

Each release branch references a specific TM version. When the glossary changes, stale TM entries are
re-translated and archived.

---
