"""مولّد تلقائياً — مكتبة maturin_import_hook لـ APL.

مكتبة maturin_import_hook للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية maturin_import_hook، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MATURIN_IMPORT_HOOK_FUNCS = {
    "ماتورين_يمبورت_هوك_بروجيكت_يمبورتير_افتراضي_بروجيكت_ملف_سيرتشير": "maturin_import_hook.project_importer.DefaultProjectFileSearcher",
    "ماتورين_يمبورت_هوك_بروجيكت_يمبورتير_افتراضي_بروجيكت_ملف_سيرتشير_جلب_ساورك_باثس": "maturin_import_hook.project_importer.DefaultProjectFileSearcher.get_source_paths",
    "ماتورين_يمبورت_هوك_بروجيكت_يمبورتير_افتراضي_بروجيكت_ملف_سيرتشير_جلب_فيليس_ين_دير": "maturin_import_hook.project_importer.DefaultProjectFileSearcher.get_files_in_dir",
    "ماتورين_يمبورت_هوك_بروجيكت_يمبورتير_افتراضي_بروجيكت_ملف_سيرتشير_جلب_ينستالاتيون_باثس": "maturin_import_hook.project_importer.DefaultProjectFileSearcher.get_installation_paths",
    "ماتورين_يمبورت_هوك_بروجيكت_يمبورتير_بروجيكت_ملف_سيرتشير": "maturin_import_hook.project_importer.ProjectFileSearcher",
    "ماتورين_يمبورت_هوك_بروجيكت_يمبورتير_بروجيكت_ملف_سيرتشير_جلب_ساورك_باثس": "maturin_import_hook.project_importer.ProjectFileSearcher.get_source_paths",
    "ماتورين_يمبورت_هوك_بروجيكت_يمبورتير_بروجيكت_ملف_سيرتشير_جلب_ينستالاتيون_باثس": "maturin_import_hook.project_importer.ProjectFileSearcher.get_installation_paths",
    "ماتورين_يمبورت_هوك_بروجيكت_يمبورتير_ماتورين_بروجيكت_يمبورتير": "maturin_import_hook.project_importer.MaturinProjectImporter",
    "ماتورين_يمبورت_هوك_بروجيكت_يمبورتير_ماتورين_بروجيكت_يمبورتير_جد_سبيك": "maturin_import_hook.project_importer.MaturinProjectImporter.find_spec",
    "ماتورين_يمبورت_هوك_بروجيكت_يمبورتير_ماتورين_بروجيكت_يمبورتير_جد_ماتورين": "maturin_import_hook.project_importer.MaturinProjectImporter.find_maturin",
    "ماتورين_يمبورت_هوك_بروجيكت_يمبورتير_ماتورين_بروجيكت_يمبورتير_جلب_سيتينجس": "maturin_import_hook.project_importer.MaturinProjectImporter.get_settings",
    "ماتورين_يمبورت_هوك_بروجيكت_يمبورتير_ماتورين_بروجيكت_يمبورتير_ينفاليدات_كاتشيس": "maturin_import_hook.project_importer.MaturinProjectImporter.invalidate_caches",
    "ماتورين_يمبورت_هوك_بروجيكت_يمبورتير_هل_ينستاليد": "maturin_import_hook.project_importer.is_installed",
    "ماتورين_يمبورت_هوك_بروجيكت_يمبورتير_ونينستال": "maturin_import_hook.project_importer.uninstall",
    "ماتورين_يمبورت_هوك_بروجيكت_يمبورتير_ينستال": "maturin_import_hook.project_importer.install",
    "ماتورين_يمبورت_هوك_خطأ_ماتورين_خطأ": "maturin_import_hook.error.MaturinError",
    "ماتورين_يمبورت_هوك_خطأ_يمبورت_هوك_خطأ": "maturin_import_hook.error.ImportHookError",
    "ماتورين_يمبورت_هوك_روست_ملف_يمبورتير_ماتورين_روست_ملف_يمبورتير": "maturin_import_hook.rust_file_importer.MaturinRustFileImporter",
    "ماتورين_يمبورت_هوك_روست_ملف_يمبورتير_ماتورين_روست_ملف_يمبورتير_جد_سبيك": "maturin_import_hook.rust_file_importer.MaturinRustFileImporter.find_spec",
    "ماتورين_يمبورت_هوك_روست_ملف_يمبورتير_ماتورين_روست_ملف_يمبورتير_جد_ماتورين": "maturin_import_hook.rust_file_importer.MaturinRustFileImporter.find_maturin",
    "ماتورين_يمبورت_هوك_روست_ملف_يمبورتير_ماتورين_روست_ملف_يمبورتير_جلب_ساورك_فيليس": "maturin_import_hook.rust_file_importer.MaturinRustFileImporter.get_source_files",
    "ماتورين_يمبورت_هوك_روست_ملف_يمبورتير_ماتورين_روست_ملف_يمبورتير_جلب_سيتينجس": "maturin_import_hook.rust_file_importer.MaturinRustFileImporter.get_settings",
    "ماتورين_يمبورت_هوك_روست_ملف_يمبورتير_ماتورين_روست_ملف_يمبورتير_جينيرات_بروجيكت_فور_سينجل_روست_ملف": "maturin_import_hook.rust_file_importer.MaturinRustFileImporter.generate_project_for_single_rust_file",
    "ماتورين_يمبورت_هوك_روست_ملف_يمبورتير_هل_ينستاليد": "maturin_import_hook.rust_file_importer.is_installed",
    "ماتورين_يمبورت_هوك_روست_ملف_يمبورتير_ونينستال": "maturin_import_hook.rust_file_importer.uninstall",
    "ماتورين_يمبورت_هوك_روست_ملف_يمبورتير_ينستال": "maturin_import_hook.rust_file_importer.install",
    "ماتورين_يمبورت_هوك_سيتينجس_ماتورين_سيتينجس": "maturin_import_hook.settings.MaturinSettings",
    "ماتورين_يمبورت_هوك_سيتينجس_ماتورين_سيتينجس_إلى_ارجس": "maturin_import_hook.settings.MaturinSettings.to_args",
    "ماتورين_يمبورت_هوك_سيتينجس_ماتورين_سيتينجس_افتراضي": "maturin_import_hook.settings.MaturinSettings.default",
    "ماتورين_يمبورت_هوك_سيتينجس_ماتورين_سيتينجس_بارسير": "maturin_import_hook.settings.MaturinSettings.parser",
    "ماتورين_يمبورت_هوك_سيتينجس_ماتورين_سيتينجس_فروم_ارجس": "maturin_import_hook.settings.MaturinSettings.from_args",
    "ماتورين_يمبورت_هوك_سيتينجس_نون_يكسيتينج_ارجومينت_بارسير": "maturin_import_hook.settings.NonExitingArgumentParser",
    "ماتورين_يمبورت_هوك_سيتينجس_نون_يكسيتينج_ارجومينت_بارسير_خطأ": "maturin_import_hook.settings.NonExitingArgumentParser.error",
    "ماتورين_يمبورت_هوك_سيتينجس_نون_يكسيتينج_ارجومينت_بارسير_يكسيت": "maturin_import_hook.settings.NonExitingArgumentParser.exit",
    "ماتورين_يمبورت_هوك_ونينستال": "maturin_import_hook.uninstall",
    "ماتورين_يمبورت_هوك_ينستال": "maturin_import_hook.install",
}

MATURIN_IMPORT_HOOK_CONSTS = {
    "ماتورين_يمبورت_هوك_روست_ملف_يمبورتير_TYPE_تشيكينج": "maturin_import_hook.rust_file_importer.TYPE_CHECKING",
}

IMPORT_MODULES = ['maturin_import_hook', 'maturin_import_hook.error', 'maturin_import_hook.project_importer', 'maturin_import_hook.rust_file_importer', 'maturin_import_hook.settings']
IMPORT_CHECK = r"(?<![\w.])(?:maturin_import_hook)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MATURIN_IMPORT_HOOK_HELP = [
    "# maturin_import_hook - مكتبة maturin_import_hook للغة APL",
]

_MATURIN_IMPORT_HOOK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _maturin_import_hook_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MATURIN_IMPORT_HOOK_CONSTS:
        return MATURIN_IMPORT_HOOK_CONSTS[word]
    if word in MATURIN_IMPORT_HOOK_FUNCS:
        return MATURIN_IMPORT_HOOK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MATURIN_IMPORT_HOOK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MATURIN_IMPORT_HOOK_TOKEN.sub(_maturin_import_hook_replace, text)
