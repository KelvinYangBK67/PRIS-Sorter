from __future__ import annotations

from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from tkinter.scrolledtext import ScrolledText

from pris_sorter.config_io import load_config, save_config
from pris_sorter.models import MatchResult, Rule
from pris_sorter.sort_engine import build_plan, cleanup_empty_directories, execute_plan, scan_files

CONFIG_PATH = Path("config/rules.json")

I18N = {
    "en": {
        "app_title": "PRIS Sorter V1",
        "rule_editor": "Rule Editor",
        "language": "Language:",
        "input_folder": "Input folder:",
        "default_target": "Default target path:",
        "unmatched_files": "Unmatched files:",
        "cleanup_empty": "Delete empty folders after execution (including source folder if empty)",
        "rules_title": "Rules (top to bottom priority)",
        "log_title": "Preview / Execution Log",
        "add": "Add",
        "edit": "Edit",
        "delete": "Delete",
        "save_rules": "Save Rules",
        "preview": "Preview",
        "start_sorting": "Start Sorting",
        "browse": "Browse",
        "cancel": "Cancel",
        "save": "Save",
        "rule_name": "Rule name",
        "enabled": "Enabled",
        "use": "Use",
        "filename_starts": "Filename starts with",
        "filename_contains": "Filename contains (csv)",
        "extensions": "Extensions (csv)",
        "source_contains": "Source path contains (csv)",
        "target_optional": "Target base dir (optional)",
        "date_source": "Date source",
        "date_format": "Date format",
        "validation": "Validation",
        "rule_name_required": "Rule name is required.",
        "input": "Input",
        "please_select_input": "Please select an input folder.",
        "input_not_exist": "Input folder does not exist.",
        "confirm": "Confirm",
        "confirm_text": "Will move {move} files\\nWill skip {skip} files\\n\\nExecute now?",
        "deleted_rule": "Deleted rule: {name}",
        "rules_saved": "Rules saved: {path}",
        "preview_input": "Preview input: {path}",
        "move_skip": "Move: {move}, Skip: {skip}",
        "execution_complete": "Execution complete. Moved={moved}, Skipped={skipped}",
        "removed_empty": "Removed empty folders: {count}",
        "select_input": "Select input folder",
        "select_target": "Select target folder",
        "select_default_target": "Select default target folder",
    },
    "zh-TW": {
        "app_title": "\u6a94\u6848\u6574\u7406\u5668 V1",
        "rule_editor": "\u898f\u5247\u7de8\u8f2f\u5668",
        "language": "\u8a9e\u8a00\uff1a",
        "input_folder": "\u8f38\u5165\u8cc7\u6599\u593e\uff1a",
        "default_target": "\u9810\u8a2d\u76ee\u6a19\u8def\u5f91\uff1a",
        "unmatched_files": "\u672a\u547d\u4e2d\u6a94\u6848\uff1a",
        "cleanup_empty": "\u57f7\u884c\u5f8c\u522a\u9664\u7a7a\u8cc7\u6599\u593e\uff08\u542b\u4f86\u6e90\u6839\u76ee\u9304\uff09",
        "rules_title": "\u898f\u5247\uff08\u7531\u4e0a\u5230\u4e0b\u512a\u5148\uff09",
        "log_title": "\u9810\u89bd / \u57f7\u884c\u65e5\u8a8c",
        "add": "\u65b0\u589e",
        "edit": "\u7de8\u8f2f",
        "delete": "\u522a\u9664",
        "save_rules": "\u5132\u5b58\u898f\u5247",
        "preview": "\u9810\u89bd",
        "start_sorting": "\u958b\u59cb\u6574\u7406",
        "browse": "\u700f\u89bd",
        "cancel": "\u53d6\u6d88",
        "save": "\u5132\u5b58",
        "rule_name": "\u898f\u5247\u540d\u7a31",
        "enabled": "\u555f\u7528",
        "use": "\u555f\u7528",
        "filename_starts": "\u6a94\u540d\u958b\u982d",
        "filename_contains": "\u6a94\u540d\u5305\u542b\uff08csv\uff09",
        "extensions": "\u526f\u6a94\u540d\uff08csv\uff09",
        "source_contains": "\u4f86\u6e90\u8def\u5f91\u5305\u542b\uff08csv\uff09",
        "target_optional": "\u76ee\u6a19\u57fa\u5e95\u8def\u5f91\uff08\u9078\u586b\uff09",
        "date_source": "\u65e5\u671f\u4f86\u6e90",
        "date_format": "\u65e5\u671f\u683c\u5f0f",
        "validation": "\u6aa2\u6838",
        "rule_name_required": "\u898f\u5247\u540d\u7a31\u5fc5\u586b",
        "input": "\u8f38\u5165",
        "please_select_input": "\u8acb\u5148\u9078\u64c7\u8f38\u5165\u8cc7\u6599\u593e",
        "input_not_exist": "\u8f38\u5165\u8cc7\u6599\u593e\u4e0d\u5b58\u5728",
        "confirm": "\u78ba\u8a8d",
        "confirm_text": "\u5c07\u79fb\u52d5 {move} \u500b\u6a94\u6848\\n\u5c07\u7565\u904e {skip} \u500b\u6a94\u6848\\n\\n\u8981\u7acb\u5373\u57f7\u884c\u55ce\uff1f",
        "deleted_rule": "\u5df2\u522a\u9664\u898f\u5247\uff1a{name}",
        "rules_saved": "\u898f\u5247\u5df2\u5132\u5b58\uff1a{path}",
        "preview_input": "\u9810\u89bd\u8f38\u5165\uff1a{path}",
        "move_skip": "\u79fb\u52d5\uff1a{move}\uff0c\u7565\u904e\uff1a{skip}",
        "execution_complete": "\u57f7\u884c\u5b8c\u6210\u3002\u79fb\u52d5={moved}\uff0c\u7565\u904e={skipped}",
        "removed_empty": "\u5df2\u522a\u9664\u7a7a\u8cc7\u6599\u593e\uff1a{count}",
        "select_input": "\u9078\u64c7\u8f38\u5165\u8cc7\u6599\u593e",
        "select_target": "\u9078\u64c7\u76ee\u6a19\u8cc7\u6599\u593e",
        "select_default_target": "\u9078\u64c7\u9810\u8a2d\u76ee\u6a19\u8cc7\u6599\u593e",
    },
    "de": {
        "app_title": "PRIS Sortierer V1",
        "rule_editor": "Regel Editor",
        "language": "Sprache:",
        "input_folder": "Eingabeordner:",
        "default_target": "Standard Zielpfad:",
        "unmatched_files": "Nicht passende Dateien:",
        "cleanup_empty": "Leere Ordner nach Ausfuehrung loeschen (inkl. Quellordner, wenn leer)",
        "rules_title": "Regeln (oben nach unten priorisiert)",
        "log_title": "Vorschau / Protokoll",
        "add": "Hinzufuegen",
        "edit": "Bearbeiten",
        "delete": "Loeschen",
        "save_rules": "Regeln speichern",
        "preview": "Vorschau",
        "start_sorting": "Sortieren starten",
        "browse": "Durchsuchen",
        "cancel": "Abbrechen",
        "save": "Speichern",
        "rule_name": "Regelname",
        "enabled": "Aktiviert",
        "use": "Nutzen",
        "filename_starts": "Dateiname beginnt mit",
        "filename_contains": "Dateiname enthaelt (csv)",
        "extensions": "Dateiendungen (csv)",
        "source_contains": "Quellpfad enthaelt (csv)",
        "target_optional": "Zielbasisordner (optional)",
        "date_source": "Datumsquelle",
        "date_format": "Datumsformat",
        "validation": "Validierung",
        "rule_name_required": "Regelname ist erforderlich.",
        "input": "Eingabe",
        "please_select_input": "Bitte waehlen Sie einen Eingabeordner.",
        "input_not_exist": "Eingabeordner existiert nicht.",
        "confirm": "Bestaetigen",
        "confirm_text": "{move} Dateien werden verschoben\\n{skip} Dateien werden uebersprungen\\n\\nJetzt ausfuehren?",
        "deleted_rule": "Regel geloescht: {name}",
        "rules_saved": "Regeln gespeichert: {path}",
        "preview_input": "Vorschau Eingabe: {path}",
        "move_skip": "Verschieben: {move}, Ueberspringen: {skip}",
        "execution_complete": "Fertig. Verschoben={moved}, Uebersprungen={skipped}",
        "removed_empty": "Leere Ordner entfernt: {count}",
        "select_input": "Eingabeordner waehlen",
        "select_target": "Zielordner waehlen",
        "select_default_target": "Standard Zielordner waehlen",
    },
    "hi": {
        "app_title": "PRIS सॉर्टर V1",
        "rule_editor": "नियम संपादक",
        "language": "भाषा:",
        "input_folder": "इनपुट फ़ोल्डर:",
        "default_target": "डिफ़ॉल्ट लक्ष्य पथ:",
        "unmatched_files": "अमिलित फ़ाइलें:",
        "cleanup_empty": "कार्य पूरा होने के बाद खाली फ़ोल्डर हटाएँ (यदि स्रोत फ़ोल्डर खाली हो तो उसे भी)",
        "rules_title": "नियम (ऊपर से नीचे प्राथमिकता)",
        "log_title": "पूर्वावलोकन / कार्य-दैनंदिनी",
        "add": "जोड़ें",
        "edit": "संपादित करें",
        "delete": "हटाएँ",
        "save_rules": "नियम सहेजें",
        "preview": "पूर्वावलोकन",
        "start_sorting": "छँटाई प्रारम्भ करें",
        "browse": "ब्राउज़",
        "cancel": "रद्द करें",
        "save": "सहेजें",
        "rule_name": "नियम का नाम",
        "enabled": "सक्रिय",
        "use": "प्रयोग करें",
        "filename_starts": "फ़ाइल-नाम इससे आरम्भ होता है",
        "filename_contains": "फ़ाइल-नाम में यह हो (csv)",
        "extensions": "फ़ाइल एक्सटेंशन (csv)",
        "source_contains": "स्रोत पथ में यह हो (csv)",
        "target_optional": "लक्ष्य मूल निर्देशिका (वैकल्पिक)",
        "date_source": "तिथि स्रोत",
        "date_format": "तिथि प्रारूप",
        "validation": "सत्यापन",
        "rule_name_required": "नियम का नाम आवश्यक है।",
        "input": "इनपुट",
        "please_select_input": "कृपया पहले एक इनपुट फ़ोल्डर चुनें।",
        "input_not_exist": "इनपुट फ़ोल्डर मौजूद नहीं है।",
        "confirm": "पुष्टि करें",
        "confirm_text": "{move} फ़ाइलें स्थानान्तरित होंगी\\n{skip} फ़ाइलें छोड़ी जाएँगी\\n\\nक्या अभी कार्य चलाएँ?",
        "deleted_rule": "हटाया गया नियम: {name}",
        "rules_saved": "नियम सहेजे गए: {path}",
        "preview_input": "पूर्वावलोकन इनपुट: {path}",
        "move_skip": "स्थानान्तरित: {move}, छोड़ी गईं: {skip}",
        "execution_complete": "कार्य पूर्ण। स्थानान्तरित={moved}, छोड़ी गईं={skipped}",
        "removed_empty": "हटाए गए खाली फ़ोल्डर: {count}",
        "select_input": "इनपुट फ़ोल्डर चुनें",
        "select_target": "लक्ष्य फ़ोल्डर चुनें",
        "select_default_target": "डिफ़ॉल्ट लक्ष्य फ़ोल्डर चुनें",
    },
    "sa": {
        "app_title": "PRIS सञ्चायकः V1",
        "rule_editor": "नियमसम्पादकः",
        "language": "भाषा:",
        "input_folder": "आदानसञ्चिकाकोशः:",
        "default_target": "पूर्वनिर्धारितलक्ष्यपथः:",
        "unmatched_files": "अननुरूपसञ्चिकाः:",
        "cleanup_empty": "कार्यसमाप्तेः अनन्तरं रिक्तकोशान् अपाकरोतु (मूलकोशोऽपि यदि रिक्तः भवेत्)",
        "rules_title": "नियमाः (उपरितनात् अधस्तनपर्यन्तं प्राधान्यक्रमेण)",
        "log_title": "पूर्वावलोकनम् / कार्यवृत्तान्तः",
        "add": "योजय",
        "edit": "सम्पादय",
        "delete": "अपाकुरु",
        "save_rules": "नियमान् सञ्चय",
        "preview": "पूर्वावलोकनम्",
        "start_sorting": "वर्गीकरणं प्रारभस्व",
        "browse": "अन्विष",
        "cancel": "निरस्य",
        "save": "सञ्चय",
        "rule_name": "नियमनाम",
        "enabled": "सक्रियम्",
        "use": "उपयुज्यताम्",
        "filename_starts": "सञ्चिकानाम एतेन आरभते",
        "filename_contains": "सञ्चिकानाम्नि एतानि सन्ति (csv)",
        "extensions": "सञ्चिकान्ताः (csv)",
        "source_contains": "मूलपथे एतानि सन्ति (csv)",
        "target_optional": "लक्ष्यमूलनिर्देशिका (वैकल्पिकी)",
        "date_source": "दिनाङ्कस्रोतः",
        "date_format": "दिनाङ्करूपम्",
        "validation": "वैधीकरणम्",
        "rule_name_required": "नियमनाम आवश्यकम्।",
        "input": "आदानम्",
        "please_select_input": "कृपया आदानसञ्चिकाकोशं वृणुत।",
        "input_not_exist": "आदानसञ्चिकाकोशः न विद्यते।",
        "confirm": "पुष्टिः",
        "confirm_text": "{move} सञ्चिकाः स्थानान्तरिताः भविष्यन्ति\\n{skip} सञ्चिकाः परिहरिष्यन्ते\\n\\nकिमिदानीं कार्यं प्रवर्त्यताम्?",
        "deleted_rule": "अपाकृतो नियमः: {name}",
        "rules_saved": "नियमाः सञ्चिताः: {path}",
        "preview_input": "पूर्वावलोकनादानम्: {path}",
        "move_skip": "स्थानान्तरणम्: {move}, परिहारः: {skip}",
        "execution_complete": "कार्यं समाप्तम्। स्थानान्तरिताः={moved}, परिहृताः={skipped}",
        "removed_empty": "अपाकृताः रिक्तकोशाः: {count}",
        "select_input": "आदानसञ्चिकाकोशं वृणुत",
        "select_target": "लक्ष्यकोशं वृणुत",
        "select_default_target": "पूर्वनिर्धारितलक्ष्यकोशं वृणुत",
    },
}

LANGUAGE_DISPLAY = {
    "fixed": {
        "zh-TW": "繁體中文",
        "en": "English",
        "de": "Deutsch",
        "hi": "हिन्दी",
        "sa": "संस्कृतम्",
    }
}

DATE_SOURCE_DISPLAY = {
    "en": {
        "filename_or_mtime": "Filename or Modified",
        "filename": "Filename",
        "mtime": "Modified Time",
        "ctime": "Created Time",
        "capture_or_mtime": "Capture or Modified",
    },
    "zh-TW": {
        "filename_or_mtime": "\u6a94\u540d\u6216\u4fee\u6539\u6642\u9593",
        "filename": "\u6a94\u540d",
        "mtime": "\u4fee\u6539\u6642\u9593",
        "ctime": "\u5efa\u7acb\u6642\u9593",
        "capture_or_mtime": "\u62cd\u651d\u65e5\u671f\u6216\u4fee\u6539\u6642\u9593",
    },
    "de": {
        "filename_or_mtime": "Dateiname oder Geaendert",
        "filename": "Dateiname",
        "mtime": "Aenderungszeit",
        "ctime": "Erstellzeit",
        "capture_or_mtime": "Aufnahme oder Geaendert",
    },
    "hi": {
        "filename_or_mtime": "फ़ाइल-नाम या संशोधित समय",
        "filename": "फ़ाइल-नाम",
        "mtime": "संशोधित समय",
        "ctime": "निर्माण समय",
        "capture_or_mtime": "कैप्चर समय या संशोधित समय",
    },
    "sa": {
        "filename_or_mtime": "सञ्चिकानाम वा परिवर्तितकालः",
        "filename": "सञ्चिकानाम",
        "mtime": "परिवर्तितकालः",
        "ctime": "निर्मितिकालः",
        "capture_or_mtime": "ग्रहणकालो वा परिवर्तितकालः",
    },
}

UNMATCHED_DISPLAY = {
    "en": {"skip": "Skip", "misc": "Move to misc", "custom": "Move to custom folder"},
    "zh-TW": {"skip": "略過", "misc": "移到 misc", "custom": "移到自訂資料夾"},
    "de": {"skip": "Ueberspringen", "misc": "Nach misc verschieben", "custom": "In benutzerdefinierten Ordner"},
    "hi": {"skip": "छोड़ें", "misc": "misc में ले जाएँ", "custom": "कस्टम फ़ोल्डर में ले जाएँ"},
    "sa": {"skip": "परिहर", "misc": "misc-कोशे स्थापय", "custom": "स्वनिर्धारितकोशे स्थापय"},
}


def _display_map(table: dict[str, dict[str, str]], lang: str) -> dict[str, str]:
    if "fixed" in table:
        return table["fixed"]
    return table.get(lang, table["en"])


def _reverse_map(m: dict[str, str]) -> dict[str, str]:
    return {v: k for k, v in m.items()}


class RuleEditor(tk.Toplevel):
    def __init__(self, master: tk.Misc, rule: Rule | None = None, tr=None, lang: str = "en") -> None:
        super().__init__(master)
        self._tr = tr or (lambda k, **kwargs: I18N["en"].get(k, k).format(**kwargs))
        self._lang = lang if lang in I18N else "en"
        self._date_map = _display_map(DATE_SOURCE_DISPLAY, self._lang)
        self._date_rev = _reverse_map(self._date_map)

        self.title(self._tr("rule_editor"))
        self.geometry("640x520")
        self.resizable(False, False)
        self.result: Rule | None = None

        current = rule or Rule(name="New Rule")

        self.var_name = tk.StringVar(value=current.name)
        self.var_enabled = tk.BooleanVar(value=current.enabled)
        self.var_use_prefix = tk.BooleanVar(value=current.use_filename_prefix)
        self.var_prefix = tk.StringVar(value=current.filename_prefix)
        self.var_use_contains = tk.BooleanVar(value=current.use_filename_contains)
        self.var_contains = tk.StringVar(value=", ".join(current.filename_contains))
        self.var_use_ext = tk.BooleanVar(value=current.use_extensions)
        self.var_ext = tk.StringVar(value=", ".join(current.extensions))
        self.var_use_source = tk.BooleanVar(value=current.use_source_path_contains)
        self.var_src = tk.StringVar(value=", ".join(current.source_path_contains))
        self.var_target = tk.StringVar(value=current.target_base_dir)
        self.var_date_source = tk.StringVar(value=self._date_map.get(current.date_source, self._date_map["filename_or_mtime"]))
        self.var_date_format = tk.StringVar(value=current.date_output_format)

        body = tk.Frame(self, padx=12, pady=12)
        body.pack(fill=tk.BOTH, expand=True)
        body.columnconfigure(1, weight=1)

        row = 0

        def add_row(label: str, widget: tk.Widget) -> None:
            nonlocal row
            tk.Label(body, text=label, width=24, anchor="w").grid(row=row, column=0, sticky="w", pady=4)
            widget.grid(row=row, column=1, sticky="ew", pady=4)
            row += 1

        add_row(self._tr("rule_name"), tk.Entry(body, textvariable=self.var_name))
        add_row(self._tr("enabled"), tk.Checkbutton(body, variable=self.var_enabled))

        prefix_row = tk.Frame(body)
        tk.Checkbutton(prefix_row, text=self._tr("use"), variable=self.var_use_prefix, command=self.update_field_states).pack(side=tk.LEFT)
        self.entry_prefix = tk.Entry(prefix_row, textvariable=self.var_prefix)
        self.entry_prefix.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(8, 0))
        add_row(self._tr("filename_starts"), prefix_row)

        contains_row = tk.Frame(body)
        tk.Checkbutton(contains_row, text=self._tr("use"), variable=self.var_use_contains, command=self.update_field_states).pack(side=tk.LEFT)
        self.entry_contains = tk.Entry(contains_row, textvariable=self.var_contains)
        self.entry_contains.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(8, 0))
        add_row(self._tr("filename_contains"), contains_row)

        ext_row = tk.Frame(body)
        tk.Checkbutton(ext_row, text=self._tr("use"), variable=self.var_use_ext, command=self.update_field_states).pack(side=tk.LEFT)
        self.entry_ext = tk.Entry(ext_row, textvariable=self.var_ext)
        self.entry_ext.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(8, 0))
        add_row(self._tr("extensions"), ext_row)

        src_row = tk.Frame(body)
        tk.Checkbutton(src_row, text=self._tr("use"), variable=self.var_use_source, command=self.update_field_states).pack(side=tk.LEFT)
        self.entry_src = tk.Entry(src_row, textvariable=self.var_src)
        self.entry_src.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(8, 0))
        add_row(self._tr("source_contains"), src_row)

        target_row = tk.Frame(body)
        tk.Entry(target_row, textvariable=self.var_target).pack(side=tk.LEFT, fill=tk.X, expand=True)
        tk.Button(target_row, text=self._tr("browse"), command=self.pick_target).pack(side=tk.LEFT, padx=(8, 0))
        add_row(self._tr("target_optional"), target_row)

        date_values = list(self._date_map.values())
        date_combo = ttk.Combobox(body, state="readonly", values=date_values, textvariable=self.var_date_source)
        add_row(self._tr("date_source"), date_combo)
        add_row(self._tr("date_format"), tk.Entry(body, textvariable=self.var_date_format))

        actions = tk.Frame(body)
        actions.grid(row=row, column=0, columnspan=2, sticky="e", pady=(12, 0))
        tk.Button(actions, text=self._tr("cancel"), command=self.destroy).pack(side=tk.RIGHT)
        tk.Button(actions, text=self._tr("save"), command=self.on_save).pack(side=tk.RIGHT, padx=(0, 8))

        self.update_field_states()

    def update_field_states(self) -> None:
        self.entry_prefix.config(state=("normal" if self.var_use_prefix.get() else "disabled"))
        self.entry_contains.config(state=("normal" if self.var_use_contains.get() else "disabled"))
        self.entry_ext.config(state=("normal" if self.var_use_ext.get() else "disabled"))
        self.entry_src.config(state=("normal" if self.var_use_source.get() else "disabled"))

    def pick_target(self) -> None:
        folder = filedialog.askdirectory(title=self._tr("select_target"))
        if folder:
            self.var_target.set(folder)

    def on_save(self) -> None:
        name = self.var_name.get().strip()
        if not name:
            messagebox.showerror(self._tr("validation"), self._tr("rule_name_required"))
            return

        self.result = Rule(
            name=name,
            enabled=self.var_enabled.get(),
            use_filename_prefix=self.var_use_prefix.get(),
            filename_prefix=self.var_prefix.get().strip(),
            use_filename_contains=self.var_use_contains.get(),
            filename_contains=[x.strip() for x in self.var_contains.get().split(",") if x.strip()],
            use_extensions=self.var_use_ext.get(),
            extensions=[x.strip().lower() for x in self.var_ext.get().split(",") if x.strip()],
            use_source_path_contains=self.var_use_source.get(),
            source_path_contains=[x.strip() for x in self.var_src.get().split(",") if x.strip()],
            target_base_dir=self.var_target.get().strip(),
            date_source=self._date_rev.get(self.var_date_source.get(), "filename_or_mtime"),
            date_output_format=self.var_date_format.get().strip() or "%Y\\%m",
        )
        self.destroy()


class App(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.geometry("1100x700")

        self.config_data = load_config(CONFIG_PATH)
        if self.config_data.language not in I18N and self.config_data.language not in ("hi", "sa"):
            self.config_data.language = "en"

        self.preview_results: list[MatchResult] = []
        self.last_input_path: Path | None = None

        self.input_var = tk.StringVar(value="")
        self.default_target_var = tk.StringVar(value=self.config_data.default_target_dir)
        self.cleanup_empty_var = tk.BooleanVar(value=self.config_data.cleanup_empty_dirs)

        self.language_var = tk.StringVar(value=self._language_display_for(self.config_data.language))
        self.unmatched_policy_var = tk.StringVar(value=self._unmatched_display_for(self.config_data.unmatched_policy))
        self.unmatched_custom_var = tk.StringVar(value=self.config_data.unmatched_custom_name)

        self.setup_ui()
        self.refresh_rules()
        self.on_unmatched_policy_changed()

    def tr(self, key: str, **kwargs) -> str:
        lang = self.config_data.language if self.config_data.language in I18N else "en"
        template = I18N.get(lang, I18N["en"]).get(key, I18N["en"].get(key, key))
        return template.format(**kwargs)

    def _language_display_for(self, code: str) -> str:
        return _display_map(LANGUAGE_DISPLAY, self.config_data.language).get(code, code)

    def _language_code_from_display(self, label: str) -> str:
        rev = _reverse_map(_display_map(LANGUAGE_DISPLAY, self.config_data.language))
        return rev.get(label, self.config_data.language)

    def _unmatched_display_for(self, code: str) -> str:
        return _display_map(UNMATCHED_DISPLAY, self.config_data.language).get(code, "Skip")

    def _unmatched_code_from_display(self, label: str) -> str:
        rev = _reverse_map(_display_map(UNMATCHED_DISPLAY, self.config_data.language))
        return rev.get(label, "skip")

    def setup_ui(self) -> None:
        self.title(self.tr("app_title"))
        root = tk.Frame(self, padx=10, pady=10)
        root.pack(fill=tk.BOTH, expand=True)

        lang_row = tk.Frame(root)
        lang_row.pack(fill=tk.X)
        tk.Label(lang_row, text=self.tr("language")).pack(side=tk.LEFT)
        self.lang_combo = ttk.Combobox(
            lang_row,
            state="readonly",
            values=list(_display_map(LANGUAGE_DISPLAY, self.config_data.language).values()),
            width=20,
            textvariable=self.language_var,
        )
        self.lang_combo.pack(side=tk.LEFT, padx=(8, 8))
        self.lang_combo.bind("<<ComboboxSelected>>", lambda _e: self.on_language_changed())

        input_row = tk.Frame(root)
        input_row.pack(fill=tk.X, pady=(8, 0))
        tk.Label(input_row, text=self.tr("input_folder")).pack(side=tk.LEFT)
        tk.Entry(input_row, textvariable=self.input_var).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(8, 8))
        tk.Button(input_row, text=self.tr("browse"), command=self.pick_input).pack(side=tk.LEFT)

        target_row = tk.Frame(root)
        target_row.pack(fill=tk.X, pady=(8, 0))
        tk.Label(target_row, text=self.tr("default_target")).pack(side=tk.LEFT)
        tk.Entry(target_row, textvariable=self.default_target_var).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(8, 8))
        tk.Button(target_row, text=self.tr("browse"), command=self.pick_default_target).pack(side=tk.LEFT)

        unmatched_row = tk.Frame(root)
        unmatched_row.pack(fill=tk.X, pady=(8, 0))
        tk.Label(unmatched_row, text=self.tr("unmatched_files")).pack(side=tk.LEFT)
        self.unmatched_combo = ttk.Combobox(
            unmatched_row,
            state="readonly",
            values=list(_display_map(UNMATCHED_DISPLAY, self.config_data.language).values()),
            width=24,
            textvariable=self.unmatched_policy_var,
        )
        self.unmatched_combo.pack(side=tk.LEFT, padx=(8, 8))
        self.unmatched_combo.bind("<<ComboboxSelected>>", lambda _e: self.on_unmatched_policy_changed())
        self.unmatched_custom_entry = tk.Entry(unmatched_row, textvariable=self.unmatched_custom_var, width=24)
        self.unmatched_custom_entry.pack(side=tk.LEFT)

        tk.Checkbutton(root, text=self.tr("cleanup_empty"), variable=self.cleanup_empty_var).pack(anchor="w", pady=(8, 0))

        mid = tk.PanedWindow(root, orient=tk.HORIZONTAL, sashrelief=tk.RAISED)
        mid.pack(fill=tk.BOTH, expand=True, pady=(10, 10))

        left = tk.Frame(mid)
        right = tk.Frame(mid)
        mid.add(left, minsize=360)
        mid.add(right, minsize=600)

        tk.Label(left, text=self.tr("rules_title")).pack(anchor="w")
        self.rule_list = tk.Listbox(left, height=18)
        self.rule_list.pack(fill=tk.BOTH, expand=True, pady=(6, 8))

        btns = tk.Frame(left)
        btns.pack(fill=tk.X)
        tk.Button(btns, text=self.tr("add"), command=self.add_rule).pack(side=tk.LEFT)
        tk.Button(btns, text=self.tr("edit"), command=self.edit_rule).pack(side=tk.LEFT, padx=(6, 0))
        tk.Button(btns, text=self.tr("delete"), command=self.delete_rule).pack(side=tk.LEFT, padx=(6, 0))
        tk.Button(btns, text=self.tr("save_rules"), command=self.save_rules).pack(side=tk.RIGHT)

        tk.Label(right, text=self.tr("log_title")).pack(anchor="w")
        self.log = ScrolledText(right, wrap=tk.WORD, height=24)
        self.log.pack(fill=tk.BOTH, expand=True, pady=(6, 0))

        bottom = tk.Frame(root)
        bottom.pack(fill=tk.X)
        tk.Button(bottom, text=self.tr("preview"), command=self.preview).pack(side=tk.LEFT)
        tk.Button(bottom, text=self.tr("start_sorting"), command=self.execute).pack(side=tk.LEFT, padx=(8, 0))

    def on_language_changed(self) -> None:
        selected = self.language_var.get().strip()
        code = self._language_code_from_display(selected)
        if code == self.config_data.language:
            return

        self.config_data.language = code
        self.language_var.set(self._language_display_for(code))
        self.unmatched_policy_var.set(self._unmatched_display_for(self.config_data.unmatched_policy))
        save_config(CONFIG_PATH, self.config_data)

        for w in self.winfo_children():
            w.destroy()
        self.setup_ui()
        self.refresh_rules()
        self.on_unmatched_policy_changed()

    def on_unmatched_policy_changed(self) -> None:
        policy = self._unmatched_code_from_display(self.unmatched_policy_var.get())
        self.config_data.unmatched_policy = policy
        self.unmatched_custom_entry.config(state=("normal" if policy == "custom" else "disabled"))

    def log_line(self, text: str) -> None:
        self.log.insert(tk.END, text + "\n")
        self.log.see(tk.END)

    def pick_input(self) -> None:
        folder = filedialog.askdirectory(title=self.tr("select_input"))
        if folder:
            self.input_var.set(folder)

    def pick_default_target(self) -> None:
        folder = filedialog.askdirectory(title=self.tr("select_default_target"))
        if folder:
            self.default_target_var.set(folder)

    def refresh_rules(self) -> None:
        self.rule_list.delete(0, tk.END)
        for idx, rule in enumerate(self.config_data.rules, start=1):
            state = "ON" if rule.enabled else "OFF"
            self.rule_list.insert(tk.END, f"{idx:02d}. [{state}] {rule.name}")

    def add_rule(self) -> None:
        editor = RuleEditor(self, tr=self.tr, lang=self.config_data.language)
        self.wait_window(editor)
        if editor.result is not None:
            self.config_data.rules.append(editor.result)
            self.refresh_rules()

    def edit_rule(self) -> None:
        sel = self.rule_list.curselection()
        if not sel:
            return
        idx = sel[0]
        editor = RuleEditor(self, self.config_data.rules[idx], tr=self.tr, lang=self.config_data.language)
        self.wait_window(editor)
        if editor.result is not None:
            self.config_data.rules[idx] = editor.result
            self.refresh_rules()

    def delete_rule(self) -> None:
        sel = self.rule_list.curselection()
        if not sel:
            return
        idx = sel[0]
        deleted = self.config_data.rules.pop(idx)
        self.refresh_rules()
        self.log_line(self.tr("deleted_rule", name=deleted.name))

    def save_rules(self) -> None:
        self.config_data.default_target_dir = self.default_target_var.get().strip()
        self.config_data.cleanup_empty_dirs = self.cleanup_empty_var.get()
        self.config_data.unmatched_policy = self._unmatched_code_from_display(self.unmatched_policy_var.get())
        self.config_data.unmatched_custom_name = self.unmatched_custom_var.get().strip() or "misc"
        save_config(CONFIG_PATH, self.config_data)
        self.log_line(self.tr("rules_saved", path=CONFIG_PATH))

    def get_input_path(self) -> Path | None:
        raw = self.input_var.get().strip()
        if not raw:
            messagebox.showerror(self.tr("input"), self.tr("please_select_input"))
            return None
        p = Path(raw)
        if not p.exists() or not p.is_dir():
            messagebox.showerror(self.tr("input"), self.tr("input_not_exist"))
            return None
        return p

    def build_current_plan(self, input_path: Path) -> tuple[list[MatchResult], int, int]:
        self.config_data.default_target_dir = self.default_target_var.get().strip()
        self.config_data.cleanup_empty_dirs = self.cleanup_empty_var.get()
        self.config_data.unmatched_policy = self._unmatched_code_from_display(self.unmatched_policy_var.get())
        self.config_data.unmatched_custom_name = self.unmatched_custom_var.get().strip() or "misc"

        files = scan_files(input_path)
        results, _summary = build_plan(
            files,
            self.config_data.rules,
            default_target_dir=self.config_data.default_target_dir,
            source_root=input_path,
            unmatched_policy=self.config_data.unmatched_policy,
            unmatched_custom_name=self.config_data.unmatched_custom_name,
        )
        move_count = sum(1 for r in results if r.action == "move" and r.destination is not None)
        skip_count = len(results) - move_count
        return results, move_count, skip_count

    def preview(self) -> None:
        input_path = self.get_input_path()
        if input_path is None:
            return

        self.last_input_path = input_path
        self.preview_results, move_count, skip_count = self.build_current_plan(input_path)

        self.log_line("=" * 70)
        self.log_line(self.tr("preview_input", path=input_path))
        self.log_line(self.tr("move_skip", move=move_count, skip=skip_count))
        for item in self.preview_results:
            if item.action == "move" and item.destination is not None:
                self.log_line(f"MOVE | {item.source} -> {item.destination} | rule={item.matched_rule_name}")
            else:
                self.log_line(f"SKIP | {item.source} | reason={item.reason}")

    def execute(self) -> None:
        input_path = self.get_input_path()
        if input_path is None:
            return

        self.last_input_path = input_path
        self.preview_results, move_count, skip_count = self.build_current_plan(input_path)

        if not messagebox.askyesno(self.tr("confirm"), self.tr("confirm_text", move=move_count, skip=skip_count)):
            return

        summary = execute_plan(self.preview_results)
        self.log_line("=" * 70)
        self.log_line(self.tr("execution_complete", moved=summary.moved, skipped=summary.unmatched))

        if self.cleanup_empty_var.get() and self.last_input_path is not None:
            removed = cleanup_empty_directories(self.last_input_path, remove_root=True)
            self.log_line(self.tr("removed_empty", count=removed))


def run() -> None:
    app = App()
    app.mainloop()


if __name__ == "__main__":
    run()


